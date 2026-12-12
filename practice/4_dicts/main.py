import re
from dataclasses import dataclass
from datetime import datetime
from typing import Self, ClassVar
from collections import defaultdict, OrderedDict
from operator import itemgetter
from io import TextIOBase, StringIO

@dataclass
class Log:
    RE: ClassVar[re.Pattern] = re.compile(r"^(.*) -- \[(.*)\] \"(.*) (.*) (.*)\" (\d*) (\d*) (.*)$")

    ip: str
    timestamp: datetime
    method: str
    path: str
    protocol: str
    status: int
    response_size: int
    agent: str

    @classmethod
    def parse(cls, s: str) -> Self:
        m = cls.RE.match(s)
        if m is None:
            raise ValueError
        return cls(
            ip=m.group(1),
            timestamp=datetime.strptime(m.group(2), '%d/%b/%Y:%H:%M:%S'),
            method=m.group(3),
            path=m.group(4),
            protocol=m.group(5),
            status=int(m.group(6)),
            response_size=int(m.group(7)),
            agent=m.group(8),
        )

class LogParser:
    def __init__(self, stream: TextIOBase):
        self.stream = stream
        self.req_total = 0
        self.ip_count = defaultdict(int)
        self.path_count = defaultdict(int)
        self.status_count = defaultdict(int)
        self.total_response_size = 0

    @classmethod
    def from_string(cls, s: str) -> Self:
        stream = StringIO(s)
        return cls(stream)

    @staticmethod
    def top_(n: int, d: dict) -> OrderedDict:
        return OrderedDict(sorted(d.items(), key=itemgetter(1), reverse=True)[:n])

    def parse(self) -> None:
        self.req_total = 0
        self.ip_count.clear()
        self.path_count.clear()
        self.status_count.clear()
        self.total_response_size = 0
        while raw_log := self.stream.readline():
            log = Log.parse(raw_log)
            self.req_total += 1
            self.ip_count[log.ip] += 1
            self.status_count[log.status] += 1
            self.path_count[log.path] += 1
            self.total_response_size += log.response_size

    def show(self) -> None:
        print("Топ-5 адресов:")
        for ip, count in self.top_(5, self.ip_count).items():
            percent = count / self.req_total * 100
            print(f"{ip} - {count} запросов ({percent:.2f}%)")
        print()

        print("Статус-коды:")
        for status, count in self.status_count.items():
            percent = count / self.req_total * 100
            print(f'{status} - {count} запросов ({percent:.2f}%)')
        print()

        print("Топ путей:")
        for path, count in self.top_(3, self.path_count).items():
            percent = count / self.req_total * 100
            print(f'{path} - {count} запросов ({percent:.2f}%)')
        print()

        print(f"Общий размер ответа: {self.total_response_size} байт")

with open("logs.txt", "r", encoding="utf-8") as f:
    parser = LogParser(f)
    parser.parse()
    parser.show()
