import asyncio
from codebuddy_agent_sdk import query, CodeBuddyAgentOptions
from codebuddy_agent_sdk import AssistantMessage, TextBlock
import dotenv


async def main():
    options = CodeBuddyAgentOptions(
        permission_mode="bypassPermissions",
        model="glm-4.7",
    )

    async for message in query(prompt="请解释什么是递归函数", options=options):
        if isinstance(message, AssistantMessage):
            for block in message.content:
                if isinstance(block, TextBlock):
                    print(block.text)

dotenv.load_dotenv()

asyncio.run(main())
