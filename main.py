from typing import List

from time_parse_result import TimeParseResult
from time_parser import TimeParserJioNLP as TimeParser


def main():
    time_parser = TimeParser()
    text = "帮我预约明天3点到4点的会议"
    result_list: List[TimeParseResult] = time_parser.parse_time(text)
    for result in result_list:
        print(result.model_dump_json(indent=4))


if __name__ == "__main__":
    main()
