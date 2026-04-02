from app.client import call_llm
from app.schemas import load_prompt, validate_sentiment_result
import json

def run_sentiment_classifier():
    print("=== 情感分类器 ===")
    text = input("请输入一段评论：").strip()

    if not text:
        print("输入不能为空。")
        return

    system_prompt = load_prompt("sentiment_prompt.txt")

    try:
        result = call_llm(text, system_prompt)
        print("\n模型原始输出：")
        print(result)

        parsed = json.loads(result)

        if not validate_sentiment_result(parsed):
            print("\nJSON 结构不合法或字段值不符合预期。")
            return

        print("\n解析后的结果：")
        print(f"情感：{parsed['sentiment']}")
        print(f"置信度：{parsed['confidence']}")
        print(f"原因：{parsed['reason']}")
    except json.JSONDecodeError:
        print("\n返回结果不是合法 JSON，请检查 prompt 或模型输出。")
    except Exception as e:
        print(f"\n调用失败：{e}")

if __name__ == "__main__":
    run_sentiment_classifier()