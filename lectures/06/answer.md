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