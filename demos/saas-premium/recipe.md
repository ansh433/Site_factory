# Demo: saas-premium

- Theme: `dawn-ridge-01` (all primitives from `azure-horizon-01`)
- Vertical: `saas` · tone: `premium`
- Brand (invented): Clearpath
- Build: `python3 tools/compose.py demos/saas-premium`

```json
{
  "title": "Clearpath — the calm operations platform",
  "description": "Clearpath connects your tools, automates busywork and shows results in one calm dashboard.",
  "tokens": "dawn-ridge",
  "images_from": "azure-horizon-01",
  "global": {
    "brand": "Clearpath"
  },
  "sections": [
    {
      "id": "nav-azure-horizon-01-01",
      "content": {
        "links": [
          {
            "label": "Product",
            "href": "#platform"
          },
          {
            "label": "How it works",
            "href": "#process"
          },
          {
            "label": "Customers",
            "href": "#results"
          },
          {
            "label": "Security",
            "href": "#trust"
          },
          {
            "label": "Pricing",
            "href": "#contact"
          }
        ],
        "cta": "Book a demo"
      }
    },
    {
      "id": "hero-azure-horizon-01-01",
      "content": {
        "headline": "The operations platform your team will actually adopt",
        "sub": "Clearpath connects the tools you already use, automates the busywork, and shows every result in one calm dashboard.",
        "cta": "Book a demo",
        "link": "See how it works",
        "proof": "Running inside 300+ product and ops teams"
      }
    },
    {
      "id": "manifesto-azure-horizon-01-01",
      "content": {
        "p1": [
          {
            "t": "Most software asks you to change how you work.",
            "cls": "soft"
          },
          {
            "t": "Clearpath fits into the way you already work —",
            "cls": "em"
          },
          {
            "t": "your tools, your rules,",
            "cls": "soft"
          },
          {
            "t": "live in an afternoon.",
            "cls": "em"
          }
        ],
        "p2": [
          {
            "t": "No migrations.",
            "cls": "em"
          },
          {
            "t": "No six-month rollouts. Just steady wins",
            "cls": "soft"
          },
          {
            "t": "your whole team can see.",
            "cls": "em"
          }
        ]
      }
    },
    {
      "id": "features-azure-horizon-01-01",
      "content": {
        "headline": "Everything your ops team needs, nothing it doesn’t",
        "lead": "Four building blocks that work on their own and better together — each one live from day one.",
        "c1_eyebrow": "Workflows",
        "c1_title": "Tasks that route and close themselves",
        "c2_eyebrow": "Analytics",
        "c2_title": "Dashboards that predict, not just report",
        "c2_label": "Activation rate",
        "c2_from": "41.8",
        "c2_to": "46.2",
        "c2_strip": [
          {
            "k": "Churn",
            "v": "−2.4%"
          },
          {
            "k": "NPS",
            "v": "61"
          }
        ],
        "c3_eyebrow": "AI assistant",
        "c3_title": "Describe it. Clearpath builds it.",
        "c3_prompts": "When a trial account invites three teammates, alert the account owner|Every Friday, send a digest of blocked tickets by squad|If an invoice fails twice, pause the workspace and email billing",
        "c4_eyebrow": "Governance",
        "c4_title": "Admin controls your IT team will love",
        "c4_window": "Rollout checklist",
        "c4_items": [
          "Connect Slack, Jira and HubSpot",
          "Set roles and approvals",
          "Pilot with one team",
          "Roll out company-wide"
        ]
      }
    },
    {
      "id": "process-azure-horizon-01-01",
      "content": {
        "headline": "Live in days, proven in weeks",
        "steps": [
          {
            "n": "01",
            "icon": "i_layers",
            "title": "Connect",
            "body": "Plug in your existing tools with one-click integrations. No engineering tickets required."
          },
          {
            "n": "02",
            "icon": "i_flow",
            "title": "Automate",
            "body": "Turn repeatable work into workflows with templates or plain-language prompts."
          },
          {
            "n": "03",
            "icon": "i_spark",
            "title": "Measure",
            "body": "Track time saved and outcomes against your baseline, right from week one."
          }
        ]
      }
    },
    {
      "id": "directory-azure-horizon-01-01",
      "content": {
        "intro": "Trusted by teams across every stage of growth.",
        "items": [
          "Product & engineering",
          "Revenue operations",
          "Customer success",
          "Finance & billing",
          "People operations",
          "IT & security",
          "Marketing operations"
        ]
      }
    },
    {
      "id": "case-study-azure-horizon-01-01",
      "content": {
        "label": "Customer story",
        "site": "Northwind Labs · Series B",
        "site_meta": "240 people · 6 squads",
        "site_alt": "Modern office building at morning",
        "slots": [
          {
            "time": "Week 1",
            "what": "Integrations connected",
            "count": "9 tools"
          },
          {
            "time": "Week 3",
            "what": "Workflows automated",
            "count": "34 flows"
          },
          {
            "time": "Week 6",
            "what": "Teams onboarded",
            "count": "6 squads"
          }
        ],
        "kpi": "−31%",
        "kpi_label": "Time spent on manual ops",
        "subs": [
          {
            "v": "+19%",
            "k": "Activation"
          },
          {
            "v": "6 wks",
            "k": "Payback"
          }
        ],
        "outcome": "Northwind Labs gave every squad back a day a week",
        "note": "Measured with in-product time tracking against a four-week pre-launch baseline.",
        "button": "Read the story"
      }
    },
    {
      "id": "credibility-azure-horizon-01-01",
      "content": {
        "focal": "SOC 2 Type II",
        "headline_rest": "and built for teams that answer to security reviews.",
        "cta": "Visit trust center",
        "b1_title": "Backed by product-first investors",
        "b3_title": "Built by operators",
        "b3_body": "Our founders scaled ops at fast-growing software companies. We build what we wished we had.",
        "b4_title": "Enterprise-grade security",
        "b4_body": "Encryption at rest and in transit, SSO, SCIM, audit logs and data residency options.",
        "b4_items": [
          "SOC 2 Type II",
          "ISO 27001",
          "GDPR & CCPA",
          "SSO, SCIM & role-based access"
        ]
      }
    },
    {
      "id": "press-azure-horizon-01-01",
      "content": {
        "items": [
          {
            "pub": "The Ledger",
            "title": "Clearpath raises to bring calm to operations software"
          },
          {
            "pub": "Workline",
            "title": "The ops platforms teams actually keep using"
          },
          {
            "pub": "Fieldnote",
            "title": "How one Series B team reclaimed a day a week"
          },
          {
            "pub": "The Ledger",
            "title": "Why plain-language automation is winning"
          }
        ]
      }
    },
    {
      "id": "footer-azure-horizon-01-01",
      "content": {
        "headline": "See Clearpath in your stack this week",
        "cta": "Book a demo",
        "groups": [
          {
            "label": "Product",
            "links": [
              "Workflows",
              "Analytics",
              "AI assistant",
              "Governance"
            ]
          },
          {
            "label": "Company",
            "links": [
              "About",
              "Careers",
              "Press",
              "Contact"
            ]
          },
          {
            "label": "Resources",
            "links": [
              "Docs",
              "Templates",
              "Trust center"
            ]
          },
          {
            "label": "Social",
            "links": [
              "LinkedIn",
              "YouTube"
            ]
          }
        ]
      }
    }
  ]
}
```
