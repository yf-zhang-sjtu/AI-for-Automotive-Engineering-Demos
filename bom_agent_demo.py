import os
import json
import csv  
from openai import OpenAI

client = OpenAI(
    api_key="your key", 
    base_url="https://api.deepseek.com"
)

def extract_bom_data(text_content: str) -> str:
    system_prompt = """你是一个资深汽车工程师，擅长从杂乱的文本中提取工程数据。
请从用户提供的文本中，提取零件信息。
你需要提取的字段有：
1. 零件名称 (part_name)
2. 材料 (material)
3. 重量_克 (weight_g)
4. 供应商 (supplier)

【严格规则】：
1. 只输出 JSON 格式的数据（以 [ 开头，以 ] 结尾），不要输出任何解释性文字，不要使用 markdown 的 ```json 代码块。
2. 如果某个字段在文本中没有提及，填入 "未知"。
3. 如果重量单位是千克(kg)，必须换算成克(g)填进去。
4. 如果是一段话里包含多个零件，请提取为多个 JSON 对象组成的列表。"""

    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": text_content}
        ],
        temperature=0.1
    )
    return response.choices[0].message.content

if __name__ == "__main__":
    raw_text = """
    张工你好，关于别克GL8的新款外饰件报价如下：
    前保险杠总成，采用PP+EPDM材料，重量约 2.5kg，供应商是延锋彼欧。
    另外，侧裙板的材料是 ABS，供应商还没定，重量大概是 800g。
    门把手饰条就不做了，取消。
    """
    
    print("正在呼叫 AI 提取工程数据，请稍候...")
    
    try:
        json_result = extract_bom_data(raw_text)
        print("\n--- AI 提取的原始 JSON 数据 ---")
        print(json_result)
        
        data_list = json.loads(json_result)
        
        filename = "BOM_Extracted.csv"
        with open(filename, mode='w', newline='', encoding='utf-8-sig') as f:
            writer = csv.DictWriter(f, fieldnames=["part_name", "material", "weight_g", "supplier"])
            writer.writeheader()
            writer.writerows(data_list)
            
        print(f"\n✅ 数据已成功提取，并自动生成了 {filename} 表格！请用 Excel 打开它！")
        
    except Exception as e:
        print(f"\n❌ 报错了：{e}")