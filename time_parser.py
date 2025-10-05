from typing import List

import jionlp as jio

from time_parse_result import TimeParseResult


class TimeParserJioNLP:
    def parse_time(self, text: str) -> List[TimeParseResult]:
        # 调用 JioNLP 的 ner.extract_time，设置 with_parsing=True
        results = jio.ner.extract_time(text, with_parsing=True)

        parsed_results = []
        for res in results:
            # res 是 dict，包含 'text', 'offset', 'type', 'detail'
            detail = res.get("detail", {})

            # 映射到 TimeParseResult 的字段
            time_expression = res.get("text")
            time_type = detail.get("type")
            definition = detail.get("definition")
            start_time = detail.get("time")[0]
            end_time = detail.get("time")[-1]

            parsed_results.append(
                TimeParseResult(
                    time_expression=time_expression,
                    time_type=time_type,
                    definition=definition,
                    start_time=start_time,
                    end_time=end_time,
                )
            )

        return parsed_results


def main():
    text = "查询北辰饭店区域过去1小时的指标情况"
    time_analyzer = TimeAnalyzerJIO()
    results = time_analyzer.analyze(text)
    for result in results:
        print(result.model_dump_json(indent=4))


if __name__ == "__main__":
    main()
