# 导入所需的openai库
from openai import OpenAI

# 1. 设置你的API密钥 (暂时写在这里，以后会改为更安全的方式)
# 请将'你的API密钥写在这里'替换成你自己的真实密钥，例如：api_key = 'sk-abcdefg123456...'
api_key = 'sk-4708bd82bbf4419b8d9015d659fcb943'

# 2. 创建客户端，告诉程序我们要连接到哪里
# DeepSeek的API地址是 'https://api.deepseek.com'
client = OpenAI(
    api_key=api_key,
    base_url="https://api.deepseek.com"  # 指定DeepSeek的API地址
)

# 3. 定义你想要问AI的问题
user_question = "Python编程难不难学？"

print("⏳ 正在向DeepSeek AI发送请求，请稍等...")

# 4. 发送请求到DeepSeek AI，并获取回复
try:
    response = client.chat.completions.create(
        model="deepseek-chat",  # 指定使用DeepSeek的聊天模型
        messages=[
            {"role": "user", "content": user_question}  # 把我们的问题装进消息
        ],
        stream=False  # 我们先一次性获取完整回复
    )
    
    # 5. 从回复中提取出AI说的话
    ai_answer = response.choices[0].message.content
    
    # 6. 在终端中打印出对话记录
    print("\n" + "="*30)
    print(f"🧑‍💻 我的提问：{user_question}")
    print("-"*30)
    print(f"🤖 AI的回复：{ai_answer}")
    print("="*30)
    print("\n🎉 成功了！你已完成与AI的第一次程序对话！")

    print("\n" + "💬"*10)
    print("💬 进入简单对话模式（输入 'quit' 退出）...")
    print("💬"*10)
    
    # 这个 while 循环会让程序一直运行，直到你输入 quit
    while True:
        # 在终端提示你输入，并等待
        user_input = input("\n你说： ")
        
        # 检查是否要退出
        if user_input.lower() == 'quit':
            print("再见！")
            break  # break 会跳出 while 循环，结束程序
        
        # 将用户新的输入发送给AI
        try:
            new_response = client.chat.completions.create(
                model="deepseek-chat",
                messages=[
                    {"role": "user", "content": user_input}  # 注意：这里只发送了当前一轮的问题
                ],
                stream=False
            )
            new_answer = new_response.choices[0].message.content
            print(f"AI： {new_answer}")
        except Exception as e:
            print(f"AI回复出错：{e}")
    
except Exception as e:
    # 如果上面任何一步出错了，会跳到这里
    print("❌ 出错了！")
    print(f"错误信息：{e}")
    print("请检查：1. API密钥是否正确 2. 网络是否连接 3. 账户是否有余额")