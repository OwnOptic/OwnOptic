<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
  <img alt="Elliot Margot, Microsoft MVP for Microsoft 365 Copilot and Copilot Studio. Copilot connected to Copilot Studio, GitHub Copilot, Microsoft Foundry, Power Automate, Dataverse and Teams." src="assets/header-light.svg" width="100%">
</picture>

<p align="center">
  <img alt="Hi, I'm Elliot! Microsoft MVP for Microsoft 365 Copilot. I build agents in Copilot Studio. I teach Copilot new skills. Based in Lausanne, Switzerland." src="assets/typing.svg" width="100%">
</p>

## I teach Copilot to do real work 🤖⚡

I build agents in **Copilot Studio** and **Microsoft 365 Copilot**, connect them to the **Power Platform**, and write Model Context Protocol (MCP) servers so they can reach real systems without breaking them. Mostly.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/chat-dark.svg">
  <img alt="A chat with Copilot: it fixes a failed flow, publishes a helpdesk agent to Teams, sums up unread emails, finds out who named a flow badly, then connects to the coffee machine." src="assets/chat-light.svg" width="100%">
</picture>

## Try something 🎁

| Project | What you get |
| --- | --- |
| [**free-m365-copilot-agents**](https://github.com/OwnOptic/free-m365-copilot-agents) | Six free agents for Microsoft 365 Copilot. Import in Teams, done. |
| [**agent-preflight**](https://github.com/OwnOptic/agent-preflight) | Checks a Microsoft agent for risks before it takes off. |
| [**power-platform-mcp**](https://github.com/OwnOptic/power-platform-mcp) | Build, run and debug flows and Copilot Studio agents by asking. |
| [**powerplatform-solution-mcp**](https://github.com/OwnOptic/powerplatform-solution-mcp) | Drop in a Power Platform solution and ask what is inside. |
| [**deckproof-mcp**](https://github.com/OwnOptic/deckproof-mcp) | Your PowerPoint template in, clean slides out. |
| [**forecast-mcp**](https://github.com/OwnOptic/forecast-mcp) | Delivery dates and budgets with real odds. |

## Copilot in the community 🤝

- **Skill for agents:** [Copilot API Plugin Readiness](https://github.com/microsoft/cat-agent-skills/pull/444), in Microsoft's cat-agent-skills
- **Copilot component:** [Agent Instructions Review](https://github.com/pnp/spfx-copilot-components/pull/107), for the SharePoint Framework
- **Dashboard card:** [Copilot Prompt Tips](https://github.com/pnp/sp-dev-fx-aces/pull/284), for Viva Connections
- **Script:** [Microsoft 365 Copilot license report](https://github.com/pnp/script-samples/pull/1067)
- **Article:** [One Copilot Studio agent for chat and phone](https://github.com/pnp/blog/pull/2426)
- **Hands-on lab, in French:** [Build a Copilot Studio agent, step by step](https://ownoptic.github.io/lab-agent-accueil/)

## Me, in Python 🐍

```py
class Elliot(Human):
    """Microsoft MVP. Teaches Copilot to do real work."""

    home = "Lausanne, Switzerland"
    award = "Microsoft Most Valuable Professional (MVP)"
    speaks = ["English", "French", "German"]
    fuel = "coffee ☕"

    builds_with = [
        "Microsoft 365 Copilot",
        "Copilot Studio",
        "GitHub Copilot",
        "Microsoft Foundry",
        "Power Platform",
    ]

    writes = ["Python", "TypeScript", "PowerShell"]

    good_at = [
        "Teams of agents that work together",
        "Answers from company knowledge",
        "Agents that are safe to ship",
    ]

    def ask(self, question):
        if "coffee" in question.lower():
            return "Connecting to the coffee machine ... ☕"
        if "agent" in question.lower():
            return "Yes. Copilot Studio is already open."
        return "Let me ask Copilot."

    def say_hello(self):
        return "https://www.e-margot.ch"
```

```pycon
>>> elliot = Elliot()
>>> elliot.ask("Can you build us an agent?")
'Yes. Copilot Studio is already open.'
>>> elliot.ask("Coffee first?")
'Connecting to the coffee machine ... ☕'
>>> elliot.say_hello()
'https://www.e-margot.ch'
```

<p align="center">
  <a href="https://www.e-margot.ch"><b>Website</b></a> &nbsp;·&nbsp;
  <a href="https://www.linkedin.com/in/elliot-margot-52742a156/"><b>LinkedIn</b></a> &nbsp;·&nbsp;
  <a href="https://www.youtube.com/@elliotmargot"><b>YouTube</b></a>
</p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/OwnOptic/OwnOptic/output/snake-dark.svg">
  <img alt="A snake eating Elliot's contribution graph" src="https://raw.githubusercontent.com/OwnOptic/OwnOptic/output/snake-light.svg" width="100%">
</picture>

<p align="center"><sub>⭐ If one of my agents saved you an hour, a star makes my day.</sub></p>
