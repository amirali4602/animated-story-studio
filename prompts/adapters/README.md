# Provider Adapter Guidance

Provider adapters translate provider-neutral prompts into the exact schema of a connected MCP model. They are not reusable creative prompts and must not invent parameters.

## Required workflow
1. Read the connected tool description and current model schema.
2. Confirm account entitlement and balance.
3. Identify required inputs, supported media roles, durations, ratios, resolutions and parameter options.
4. Quote or calculate the exact cost using the provider's current cost tool/catalogue.
5. Check watermark, export, commercial-use and model-provider terms.
6. Build a provider-specific request without changing the creative intent.
7. Do not submit a generation unless zero cost is confirmed and the owner separately approves the batch.
8. Save model ID, tool name, parameter values, cost evidence and job ID in a prompt-run record.

## Never assume
- A model in a catalogue is enabled for the account.
- A free plan includes a free generation.
- A public voice is free to synthesize.
- Native audio is included just because a model can accept audio references.
- An output is watermark-free or commercially usable without current terms.
- A local renderer, CLI or browser automation is an approved fallback.

Use one adapter note per provider/model family only after a real connected model schema is inspected. Keep provider prices out of creative prompt files because they change.
