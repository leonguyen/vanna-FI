# main.py
import os
from fastapi import FastAPI
from vanna.servers.fastapi.routes import register_chat_routes
from vanna.servers.base import ChatHandler
from vanna.core.registry import ToolRegistry
from vanna.tools import RunSqlTool
from vanna import Agent
from vanna.integrations.sqlite import SqliteRunner
from vanna.integrations.anthropic import AnthropicLlmService
from vanna.core.user import UserResolver, User, RequestContext


class DemoUserResolver(UserResolver):
    async def resolve_user(self, request_context: RequestContext) -> User:
        return User(id="demo", email="demo@example.com", group_memberships=["admin"])


def create_app() -> FastAPI:
    app = FastAPI()

    anthropic_key = os.environ["ANTHROPIC_API_KEY"]
    model = os.environ.get("ANTHROPIC_MODEL", "claude-3-5-sonnet-latest")

    llm = AnthropicLlmService(api_key=anthropic_key, model=model)

    sqlite_path = os.environ.get("SQLITE_PATH", "./data.db")
    sql_runner = SqliteRunner(sqlite_path)

    tools = ToolRegistry()
    tools.register(RunSqlTool(sql_runner=sql_runner))

    agent = Agent(
        llm_service=llm,
        tool_registry=tools,
        user_resolver=DemoUserResolver()
    )
    chat_handler = ChatHandler(agent)
    register_chat_routes(app, chat_handler)

    @app.get("/health")
    async def health():
        return {"status": "ok"}

    return app


app = create_app()
