# tooltips.py
# -*- coding: utf-8 -*-

tooltips = {
    "api_key": "在这里填写你的API Key。如果使用OpenAI官方接口，请在 https://platform.openai.com/account/api-keys 获取。",
    "base_url": "模型的接口地址。若使用OpenAI官方：https://api.openai.com/v1。若使用Ollama本地部署，则类似 http://localhost:11434/v1。调用Gemini模型则无需填写。",
    "interface_format": "指定LLM接口兼容格式，可选DeepSeek、OpenAI、Ollama、ML Studio、Gemini等。\n\n注意："+
                        "OpenAI 兼容是指的可以通过该标准请求的任何接口，不是只允许使用api.openai.com接口\n"+
                        "例如Ollama接口格式也兼容OpenAI，可以无需修改直接使用\n"+
                        "ML Studio接口格式与OpenAI接口格式也一致。",
    "model_name": "要使用的模型名称，例如deepseek-v4-flash、gemini-3.5-flash、gpt-5.5等。如果是Ollama等，请填写你下载好的本地模型名。",
    "temperature": "生成文本的随机度。数值越大越具有发散性，越小越严谨。",
    "max_tokens": "限制单次生成的最大Token数。范围1~100000，请根据模型上下文及需求填写合适值。\n"+
                  "以下是一些常见模型的最大值：\n"+
                  "gpt-5.5：128000\n"+
                  "gpt-5.4-mini：128000\n"+
                  "gemini-3.5-flash：32768\n"+
                  "deepseek-v4-flash：8192\n"+
                  "deepseek-v4-pro：32768\n",
    "embedding_api_key": "调用Embedding模型时所需的API Key。",
    "embedding_interface_format": "Embedding模型接口风格，比如OpenAI或Ollama。",
    "embedding_url": "Embedding模型接口地址。",
    "embedding_model_name": "Embedding模型名称，如text-embedding-3-small、gemini-embedding-2。",
    "embedding_retrieval_k": "向量检索时返回的Top-K结果数量。",
    "topic": "小说的大致主题或主要故事背景描述。",
    "genre": "小说的题材类型，如玄幻、都市、科幻等。",
    "num_chapters": "小说期望的章节总数。",
    "word_number": "每章的目标字数。",
    "filepath": "生成文件存储的根目录路径。所有txt文件、向量库等放在该目录下。",
    "chapter_num": "当前正在处理的章节号，用于生成草稿或定稿操作。",
    "user_guidance": "为本章提供的一些额外指令或写作引导。",
    "characters_involved": "本章需要重点描写或影响剧情的角色名单。",
    "key_items": "在本章中出现的重要道具、线索或物品。",
    "scene_location": "本章主要发生的地点或场景描述。",
    "time_constraint": "本章剧情中涉及的时间压力或时限设置。",
    "interface_config": "选择你要使用的AI接口配置。",
    "timeout": "单次调用接口的超时时间（秒）。超时后请求将被中断并重试。",
    "architecture_llm_config": "用于生成小说整体架构（世界观、主线、人物设定等）的大模型配置。",
    "chapter_outline_llm_config": "用于生成章节目录/大纲的大模型配置。",
    "prompt_draft_llm_config": "用于生成章节正文草稿的大模型配置。",
    "final_chapter_llm_config": "用于章节定稿与润色的大模型配置。",
    "consistency_review_llm_config": "用于一致性审校（检查前后逻辑、设定冲突）的大模型配置。",
    "webdav_url": "WebDAV 服务器的地址，用于备份或同步配置文件。",
    "webdav_username": "WebDAV 服务器的登录用户名。",
    "webdav_password": "WebDAV 服务器的登录密码。",
    "proxy_enabled": "是否启用 HTTP/HTTPS 代理。",
    "proxy_address": "代理服务器地址，例如 127.0.0.1。",
    "proxy_port": "代理服务器端口，例如 7890。",
}
