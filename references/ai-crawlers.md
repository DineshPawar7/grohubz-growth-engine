# AI & Search Crawler Reference (verify user-agent docs periodically)

Purpose: decide robots.txt policy knowingly. Distinguish **search/retrieval bots** (affect whether you can appear in answers) from **training bots** (business/legal decision — ask the user).

| Operator | Token | Role |
|---|---|---|
| Google | Googlebot | Search indexing |
| Google | Google-Extended | Control token for Gemini training/grounding use; not a Search ranking factor |
| Microsoft | Bingbot | Bing + Copilot |
| OpenAI | OAI-SearchBot | ChatGPT search results |
| OpenAI | GPTBot | Training |
| OpenAI | ChatGPT-User | User-initiated fetch |
| Anthropic | Claude-SearchBot | Search quality |
| Anthropic | ClaudeBot | Training |
| Anthropic | Claude-User | User-initiated fetch |
| Perplexity | PerplexityBot | Index for answers |
| Perplexity | Perplexity-User | User-initiated fetch |
| Apple | Applebot / Applebot-Extended | Search / training control |

Guidance: Default recommendation for a growth SaaS = allow search/retrieval bots. Training-bot allowance = ask user. Check CDN/WAF/bot-protection (e.g., Cloudflare "block AI bots") since it can override robots.txt. robots.txt isn't access control. Re-verify tokens against operator docs before editing.
