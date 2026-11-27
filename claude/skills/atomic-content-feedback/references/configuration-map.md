# Content-output configuration map

Use this map to find the owning settings. Reconcile it with the connected tool schemas and the writing step's returned `config.inputs.propertyDefinitions`; those current definitions govern available fields, enum values, limits, and defaults. Inspect every returned field, including fields absent from this map. Do not send this inventory as an update payload.

## Brand-wide settings

| Feedback                                         | Inspect in the effective Brand kit                                                                                                                                   |
| ------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Voice, perspective, audience, expertise          | `tone`, `brandVoice`, `userPerspective`, `targetAudience`, `authorPersona`                                                                                           |
| Positioning and comparisons                      | `brandPointOfView`, `competitors`, `websiteUrl`                                                                                                                      |
| Terminology, banned phrases, grammar, formatting | `writingRules`                                                                                                                                                       |
| Good reference writing                           | `writingSampleUrl`, `writingSampleTitle`; read the sample before deriving rules                                                                                      |
| Language and search market                       | `preferredLanguageCode`, `serpLocationId`; preserve unless feedback changes targeting                                                                                |
| First-party LinkedIn sourcing                    | `clientLinkedInProfileUrl`; article embeds also require the writing toggle                                                                                           |
| Cover art and typography                         | `featuredImageGuidelines`, palettes, rotation/selection, colors, background, logos, layout, text visibility, spacing and font controls exposed by `update_brand_kit` |
| Chart styling                                    | `chartPrimaryColor`, `chartBackgroundColor`, `chartTextColor`, `chartFont`                                                                                           |

Avoid rewriting the whole kit for a narrow editorial correction. Identity/mention matching fields are not a substitute for writing rules. Inline-image selection instructions and cover-art direction have separate owners.

## Generate article inputs (`GENERATE_ARTICLE`)

| Output concern                                        | Inputs to inspect                                                                                                                                                    |
| ----------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Topic, title, format                                  | `keyword`, `title`, `contentType`; inspect upstream title/outline and grid bindings too                                                                              |
| SEO coverage and questions                            | `nlpTerms`, `faqs`; an empty FAQ input can still use preceding SERP People also ask                                                                                  |
| Effective brand and grounded facts                    | `brandKitId`, `knowledgeBaseIds`, `customKnowledge`; explicit knowledge selection matters, an empty selection searches none                                          |
| Reader, cluster, buying stage and conversion          | `icp`, `cluster`, `funnel`, `primaryCta`                                                                                                                             |
| Editorial, length, structure, sourcing and formatting | `additionalArticleInstructions`; preserve applicable Brand kit rules                                                                                                 |
| Embedded LinkedIn posts                               | `includeLinkedInPosts`; this embeds posts in an article, it does not create a standalone social post                                                                 |
| Sourced inline imagery                                | `includeInlineImages`, `targetImageCount`, `imageInstructions`; count is a ceiling, not a quota                                                                      |
| Evidence-based charts                                 | `includeCharts`; use only supported quantitative evidence                                                                                                            |
| Generated illustration                                | `includeAiVisuals`; independent of sourced inline images                                                                                                             |
| Process/framework diagrams                            | `includeDiagrams`; independent of charts and illustrations                                                                                                           |
| Store products                                        | `includeWooCommerceProducts`, `projectPublishingId`, `wooCommerceInstructions`, `maxProductCount`, `layout`, `columns`; verify a project-owned store before enabling |
| Saved descriptions                                    | `fullDescription`, `metaDescription`; inspect current length behavior and mapped sources                                                                             |
| Featured cover                                        | `featuredImageUrl`; an empty value triggers cover generation, disabling inline images does not disable the cover                                                     |

Some context fields are intentionally hidden from direct generation-tool schemas but exist in workflow inputs. Only update keys supported by that workflow's actual schema. Preserve exact `{{...}}` expressions rather than guessing reference names or hardcoding a single article's values.

## Other steps and sources

- Grid cells and workflow input mappings may supply topic, ICP, funnel, CTA, knowledge, or editorial text for each row. Fix the authorized source rather than severing the binding.
- Title, outline, SERP/research, internal-link, and custom LLM steps can shape or override structure, claims, links, and tone. Inspect their actual fields and model/tool settings before deciding they need changes.
- A separate featured-image step can supply `featuredImageUrl`; change that source when feedback concerns the supplied cover. Brand defaults alone may not affect an already supplied image.
- `REPURPOSE_CONTENT` produces a separate channel draft. Inspect `platform`, `type`, source `content`, `title`, `sourceUrl`, `goal`, `audience`, `cta`, `instructions`, `brandKitId`, `knowledgeBaseIds`, `includeHashtags`, and any channel-specific fields; use its current property definitions for exact names. It is distinct from LinkedIn embeds.
- Downstream editing/finalization and publishing mappings may change saved or rendered content. Trace them when observed output disagrees with writing settings. Configuration tuning does not authorize publication.
- A nested workflow may own the actual writer. Resolve its project, version, inputs, and step IDs; changing only the parent description has no effect.

## Unsupported behavior

When a control is unavailable, say which criterion it prevents and identify the concrete UI action or product gap. Do not invent fields such as `includeImages`, `includeLinkedInPost`, `editorialInput`, or a word-count input. Length can be an editorial requirement if no dedicated control exists. Preserve the workflow topology and existing outputs; `GENERATE_ARTICLE` already saves content, so no additional creation step is required.
