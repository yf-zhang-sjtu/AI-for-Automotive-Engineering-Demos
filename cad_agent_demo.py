import os
from openai import OpenAI

# ⚠️ 把下面双引号里的内容，替换成你之前保存的真实的 sk- 开头的密钥！
client = OpenAI(
    api_key="your key", 
    base_url="https://api.deepseek.com"
)

def generate_catia_vba(natural_language: str) -> str:
    system_prompt = """你是一个CATIA VBA编程专家。请根据用户的需求，生成一段可以直接粘贴到CATIA宏编辑器中运行的VBA代码。
规则：
1. 只输出VBA代码，不要输出任何解释、不要用markdown代码块包裹。
2. 使用CATIA的PartDocument和Body对象，在XY平面上创建草图，用CreateCircle画圆，再用Pad拉伸成圆柱。
3. 变量命名清晰，关键步骤加中文注释。
4. 代码开头要有 Sub CATMain()，结尾要有 End Sub。
5. 如果用户需求模糊（比如没给半径或高度），在代码中用注释标出 "请根据实际尺寸修改此处"，并给一个合理的默认值。"""

    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": natural_language}
        ],
        temperature=0.2,
        max_tokens=1000
    )
    return response.choices[0].message.content

if __name__ == "__main__":
    user_input = "画一个半径20mm、高度50mm的圆柱，放在坐标原点"
    print("正在呼叫 AI 生成 CATIA 代码，请稍候...")
    
    try:
        vba_code = generate_catia_vba(user_input)
        print("=" * 50)
        print("生成的 CATIA VBA 代码：")
        print("=" * 50)
        print(vba_code)
        
        # 把代码保存到同一个文件夹下的 txt 文件里
        with open("generated_cylinder.txt", "w", encoding="utf-8") as f:
            f.write(vba_code)
        print("\n✅ 代码已成功保存到 generated_cylinder.txt 文件中！")
    except Exception as e:
        print(f"\n❌ 报错了：{e}")