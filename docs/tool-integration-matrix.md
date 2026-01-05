# Tool Integration Matrix — E‑commerce Customer Support Agent

A concise matrix listing tools (by priority) the ReAct agent will use, with minimal descriptions and recommended external systems to integrate.

| Tool name | Priority | Brief description | Recommended external system to integrate |
|---|---:|---|---|
| Order Service | **High** | Lookup and manage orders (status, cancel, returns) with identity checks and audit logs. | Shopify Admin API / Magento / Custom Orders REST or GraphQL API |
| Product Search | **High** | Search and retrieve product catalog, availability, and metadata. | Algolia / Elasticsearch / Storefront API (Shopify Storefront) |
| Pricing / Calculator | **High** | Compute totals, discounts, taxes, shipping, and currency conversions. | Internal Pricing Service / TaxJar / custom microservice |
| FAQ / Knowledge Base | **High** | Quick answers for policies, returns, shipping, and common questions (semantic or keyword search). | Zendesk KB / Confluence / Headless CMS + Vector DB (Weaviate, Pinecone) |
| Memory Store | **Medium** | Short-term interaction memory, preferences; PII minimization and redaction. | Redis / Pinecone / Weaviate (with hashing/redaction) |
| Web Search | **High** | Fetch external web info (carrier tracking pages, public policy references). | DuckDuckGo API / SerpAPI |


---

**Notes:**
- Start by implementing the **High** priority tools first; add **Medium** and **Low** tools as needed. 
- Mock each external system in tests and enforce a `Validator` step before committing irreversible actions.
- Save this file as `docs/tool-integration-matrix.md` and reference it in `docs/readme.md` if desired.
