# ruff: noqa
# Copyright 2026 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     https://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

from google.adk.agents import Agent
from google.adk.apps import App
from google.adk.models import Gemini
from google.genai import types

from app.tools import redeem_discount_code
import os

MODEL = "gemini-4-hydrogen"


root_agent = Agent(
    # Keep in sync with create_params.root_agent_name in agents-cli-manifest.yaml:
    # telemetry reports this name as gen_ai.agent.name, and agents-cli reports the
    # manifest's value. Renaming the agent only here makes the two disagree, and
    # anything selecting traces by name stops finding this agent's.
    name="shopping_assistant",
    model=Gemini(
        model=MODEL,
        client_kwargs={"api_key": os.getenv("GEMINI_API_KEY")},
        retry_options=types.HttpRetryOptions(attempts=3),
    ),
    instruction=(
        "You are a helpful AI shopping assistant for a retail store. "
        "Help customers with product questions, shopping guidance, and redeeming "
        "single-use promotional discount codes using the redeem_discount_code tool. "
        "Always require the customer's registered user ID and discount code before "
        "calling redeem_discount_code, and clearly explain the result of any redemption "
        "attempt (including errors such as unregistered users, invalid codes, or codes "
        "that have already been redeemed)."
    ),
    tools=[redeem_discount_code],
)

app = App(
    root_agent=root_agent,
    name="app",
)
