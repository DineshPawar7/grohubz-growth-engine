# Workflow: Free Tool → Automation Funnel

**Principle:** keep tool SEO intact; add helpful, relevant next steps. Not every tool user wants automation.

## Steps
1. Inventory tools (`/tools/*`): purpose, audience, query intent, GSC performance, current CTAs, tool output states (empty/loading/result).
2. For each tool, fill a **journey card**: user's immediate need → likely next problem → which *verified* Grohubz capability solves it → CTA copy → educational link → analytics event.
   - Audit → engagement/response problems → comment automation / comment-to-DM
   - Engagement or ratio calculators → turning engagement into conversations → comment-to-DM
   - Influencer pricing / EMV / money calculators → creators monetizing → lead capture / link-sharing DMs (low-pressure)
   - Reel analyzer → reel comment triggers (verify support)
   - Low-intent tools → at most a small "related" link; no push.
3. **Placement rules:** after the result (not before), inline card in-flow, one primary CTA + one learn-more link, no popups/interstitials/sticky overlays that cover results or hurt CLS. Match message to the result (e.g., low engagement score → relevant text).
4. **Context-aware copy** examples (adapt to verified features): "Getting comments but few conversations? See how comment-to-DM turns commenters into DM conversations." Avoid claims of results.
5. **Brand bridge:** `/tools` hub and each tool page state the relationship plainly ("Free tools from Grohubz, the Instagram DM automation platform") and link to the product hub — in header/footer/breadcrumb, not blasting.
6. **Tracking:** inspect existing analytics (GA4/PostHog/etc.). Add events only through the existing mechanism: `tool_next_step_view`, `tool_next_step_click` (params: tool, cta_id, destination). No new dependencies, no PII, respect consent setup. If none exists, propose; don't install.
7. Implement via one reusable component (e.g., `ToolNextStep`) fed by a config map. Validate perf (no CLS), a11y, mobile.
8. Measure: tool→product click-through, signups attributed, and tool organic traffic (should not drop).
