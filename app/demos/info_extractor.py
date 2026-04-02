from app.client import call_llm
from app.schemas import load_prompt, validate_extract_result
import json

def run_info_extractor():
    print("=== 信息抽取器 ===")
    text = input("请输入业务描述：").strip()

    if not text:
        print("输入不能为空。")
        return

    system_prompt = load_prompt("extract_prompt.txt")

    try:
        result = call_llm(text, system_prompt)
        print("\n模型原始输出：")
        print(result)

        parsed = json.loads(result)

        if not validate_extract_result(parsed):
            print("\nJSON 结构不合法或字段值不符合预期。")
            return

        print("\n解析后的结果：")
        print(f"人名：{parsed['person_name']}")
        print(f"时间：{parsed['time']}")
        print(f"地点：{parsed['location']}")
        print(f"金额：{parsed['amount']}")
        print(f"事件摘要：{parsed['event_summary']}")
    except json.JSONDecodeError:
        print("\n返回结果不是合法 JSON，请检查 prompt 或模型输出。")
    except Exception as e:
        print(f"\n调用失败：{e}")

if __name__ == "__main__":
    run_info_extractor()