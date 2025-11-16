# PieData Code concept

## Speed / Quality balance

The main purpose of PieData is to simplify the development of well-structured,   
maintainable code when working with Code generation tools like Cursor, Claude Code, Codex, ... etc  
via PieData MCP connection  

![ProductConcept.png](ProductConcept.png)

## Frontend as Structured Output

PieData implements all ShadCN components as configurable Structured-Output Cards.
This allows the LLM to use a unified interface while still customizing style, layout, behavior, and more.

![FrontendAsSO.png](FrontendAsSO.png)

## One by one correspondence between backend and frontend

Each PieData component directly corresponds to its Frontend counterpart,  
ensuring one-to-one mirroring and simplifying integration.  

![FrontendAndBackend.png](FrontendAndBackend.png)

## Recursive Frontend generation (with Figma MCP adaptor)

PieData is an agentic MCP framework that accelerates code generation and streamlines development workflows.

![RecurseFrontendGeneration.png](RecurseFrontendGeneration.png)