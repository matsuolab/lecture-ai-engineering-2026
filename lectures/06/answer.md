# Lecture 6 – Answers

## Exercise

- **STEP 1 – Name of the tool:**

  `glossary_search_glossary`

- **STEP 2 – [tool call]:**

  ```text
  [tool call] glossary_search_glossary({'query': '3 levels'})
  ```

- **STEP 3 – [tool call]:**

  ```text
  [tool call] fetch_fetch({'url': 'https://modelcontextprotocol.io/'})
  ```

- **STEP 4 – [tool call]:**

  ```text
  [tool call]   aws_aws___search_documentation({'topics': ['general'], 'search_phrase': 'Amazon S3 versioning'})
  ```

- **Observations and Questions:**

  I learned how the Model Context Protocol (MCP) allows AI agents to connect to different tools and external services. I successfully used a glossary server, a Fetch server, and an externally hosted AWS MCP server. I also learned how an AI agent can search documentation, retrieve information from external sources, and generate responses based on the results.



## Homework

- **Level attempted:** Basic – Publish One More Tool

- **What I did:**

  I edited `app/mcp_server.py` and added the following line below the TODO comment to publish the `get_lecture_summary` tool:

  ```python
  server.tool()(tools.get_lecture_summary)
  ```

  I then checked the changes using `git status` and confirmed that `app/mcp_server.py` was the modified file.

  Without changing the agent-side configuration or code, I ran `uv run python -m app.mcp_agent --list-tools` and confirmed that `glossary_get_lecture_summary` was available.

  Next, I asked the agent, "What do we learn in Lecture 2?" using trace mode to verify that it called the newly published tool.

  Finally, I ran `uv run pytest -q` to test the implementation.

- **Result:**

  The new `glossary_get_lecture_summary` tool was successfully published and discovered by the agent. The agent called the tool and returned a summary of Lecture 2, which covers Fine-tuning and LoRA.

  All 21 tests passed successfully in 4.69 seconds.

- **What I noticed or wondered about:**

  I noticed that adding a new tool on the server side does not require changes to the agent-side configuration or code. Whenever the agent starts, it retrieves the list of available tools from the server.

  This demonstrates how MCP makes it possible to extend an AI agent's capabilities by publishing additional tools without modifying the agent itself.