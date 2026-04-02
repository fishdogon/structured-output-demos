from app.client import call_llm
from app.schemas import load_prompt, validate_ticket_result
import json

def run_ticket_classifier():
    print("=== 工单分类器 ===")
    text = input("请输入工单内容：").strip()

    if not text:
        print("输入不能为空。")
        return

    system_prompt = load_prompt("ticket_prompt.txt")

    try:
        result = call_llm(text, system_prompt)
        print("\n模型原始输出：")
        print(result)

        parsed = json.loads(result)

        if not validate_ticket_result(parsed):
            print("\nJSON 结构不合法或字段值不符合预期。")
            return

        print("\n解析后的结果：")
        print(f"分类：{parsed['category']}")
        print(f"优先级：{parsed['priority']}")
        print(f"是否转人工：{parsed['need_human']}")
        print(f"原因：{parsed['reason']}")
    except json.JSONDecodeError:
        print("\n返回结果不是合法 JSON，请检查 prompt 或模型输出。")
    except Exception as e:
        print(f"\n调用失败：{e}")

if __name__ == "__main__":
    run_ticket_classifier()