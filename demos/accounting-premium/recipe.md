# Demo: accounting-premium

- Theme: `dawn-ridge-01` (all primitives from `azure-horizon-01`)
- Vertical: `accounting` · tone: `premium`
- Brand (invented): Halberd & Wren
- Build: `python3 tools/compose.py demos/accounting-premium`

```json
{
  "title": "Halberd & Wren — accountants and advisors",
  "description": "Partner-led accountants and advisors: books, tax and monthly advice for growing businesses.",
  "tokens": "dawn-ridge",
  "images_from": "azure-horizon-01",
  "global": {
    "brand": "Halberd & Wren"
  },
  "sections": [
    {
      "id": "nav-azure-horizon-01-01",
      "content": {
        "links": [
          {
            "label": "Services",
            "href": "#platform"
          },
          {
            "label": "How we work",
            "href": "#process"
          },
          {
            "label": "Who we serve",
            "href": "#industries"
          },
          {
            "label": "Results",
            "href": "#results"
          },
          {
            "label": "About",
            "href": "#trust"
          }
        ],
        "cta": "Book a consultation"
      }
    },
    {
      "id": "hero-azure-horizon-01-01",
      "content": {
        "headline": "Clear numbers. Calm decisions. Fewer surprises.",
        "sub": "Halberd & Wren handles your books, tax and reporting — and turns them into advice you can act on every month.",
        "cta": "Book a consultation",
        "link": "How we work",
        "proof": "Advising 400+ growing businesses"
      }
    },
    {
      "id": "manifesto-azure-horizon-01-01",
      "content": {
        "p1": [
          {
            "t": "Most firms send you numbers once a year.",
            "cls": "soft"
          },
          {
            "t": "We sit beside you all year,",
            "cls": "em"
          },
          {
            "t": "inside your accounts, on your calendar,",
            "cls": "soft"
          },
          {
            "t": "answerable to your goals.",
            "cls": "em"
          }
        ],
        "p2": [
          {
            "t": "No jargon.",
            "cls": "em"
          },
          {
            "t": "No year-end panic. Just steady, honest guidance",
            "cls": "soft"
          },
          {
            "t": "you can plan around.",
            "cls": "em"
          }
        ]
      }
    },
    {
      "id": "features-azure-horizon-01-01",
      "content": {
        "headline": "Everything your finances need, under one roof",
        "lead": "Four services that work together, so your books, tax and planning always tell the same story.",
        "link": "Explore service",
        "c1_window": "This month",
        "c1_eyebrow": "Bookkeeping",
        "c1_title": "Books closed on time, every month",
        "c1_body": "Transactions reconciled and categorised, with a clear trail your auditor will thank you for.",
        "c1_rows": [
          {
            "label": "Bank reconciliation",
            "meta": "4 accounts",
            "pill_a": "Pending",
            "pill_b": "Done"
          },
          {
            "label": "Payroll journal",
            "meta": "June run",
            "pill_a": "Review",
            "pill_b": "Done"
          },
          {
            "label": "VAT return",
            "meta": "Q2",
            "pill_a": "Drafting",
            "pill_b": "Filed"
          }
        ],
        "c2_window": "Cash outlook",
        "c2_eyebrow": "Advisory",
        "c2_title": "Forecasts that tell you what’s next",
        "c2_body": "Monthly reports turn into a rolling 12-month forecast, so you can hire and invest with confidence.",
        "c2_label": "Gross margin",
        "c2_from": "38.4",
        "c2_to": "41.0",
        "c2_strip": [
          {
            "k": "Runway",
            "v": "19 mo"
          },
          {
            "k": "DSO",
            "v": "32 days"
          }
        ],
        "c3_eyebrow": "Ask your advisor",
        "c3_title": "Questions answered in plain English",
        "c3_body": "Send a question any time. A named advisor replies within one business day.",
        "c3_hint": "Ask a question",
        "c3_prompts": "Can we afford to hire two more people before the end of the year|What is the most tax-efficient way to pay myself this quarter|How much should we set aside for next year’s tax bill",
        "c4_window": "Year-end checklist",
        "c4_eyebrow": "Tax & compliance",
        "c4_title": "Deadlines handled before you think of them",
        "c4_body": "Filings prepared, reviewed and submitted on schedule — with your sign-off at every step.",
        "c4_items": [
          "Gather documents",
          "Review draft accounts",
          "Approve tax return",
          "File and confirm"
        ]
      }
    },
    {
      "id": "process-azure-horizon-01-01",
      "content": {
        "headline": "Three steps to finances you never worry about",
        "steps": [
          {
            "n": "01",
            "icon": "i_layers",
            "title": "Review",
            "body": "We start with a full health check of your books, tax position and reporting."
          },
          {
            "n": "02",
            "icon": "i_flow",
            "title": "Organise",
            "body": "We clean up, connect your bank and software, and set a monthly rhythm."
          },
          {
            "n": "03",
            "icon": "i_spark",
            "title": "Advise",
            "body": "Monthly reviews and a rolling forecast keep every decision grounded in numbers."
          }
        ]
      }
    },
    {
      "id": "directory-azure-horizon-01-01",
      "content": {
        "intro": "Specialist advice for businesses that are building something.",
        "items": [
          "Founder-led startups",
          "Professional services",
          "Property & real estate",
          "Hospitality",
          "E-commerce",
          "Healthcare practices",
          "Charities & nonprofits"
        ]
      }
    },
    {
      "id": "case-study-azure-horizon-01-01",
      "content": {
        "label": "Client story",
        "site": "Merrow Studio · Design firm",
        "site_meta": "28 people · 2 offices",
        "site_alt": "Modern studio building at morning",
        "slots": [
          {
            "time": "Month 1",
            "what": "Books cleaned and reconciled",
            "count": "3 yrs"
          },
          {
            "time": "Month 2",
            "what": "Monthly reporting live",
            "count": "12 KPIs"
          },
          {
            "time": "Month 4",
            "what": "Pricing review completed",
            "count": "14 services"
          }
        ],
        "kpi": "+22%",
        "kpi_label": "Net profit, year on year",
        "subs": [
          {
            "v": "£48k",
            "k": "Tax saved"
          },
          {
            "v": "4 mo",
            "k": "Time to result"
          }
        ],
        "outcome": "Merrow Studio grew profit by 22% without adding a single client",
        "note": "Compared with the prior financial year, using audited accounts.",
        "button": "Read the story"
      }
    },
    {
      "id": "credibility-azure-horizon-01-01",
      "content": {
        "focal": "Chartered since 1998",
        "headline_rest": "and trusted by owners who want straight answers.",
        "cta": "Meet the partners",
        "b1_title": "Accredited and regulated",
        "b1_marks": [
          "Chartered firm",
          "Registered auditor",
          "Tax adviser",
          "Cloud partner",
          "Payroll bureau",
          "Audit quality"
        ],
        "b2_title": "Trusted by growing businesses",
        "b2_marks": [
          "Merrow",
          "ALDEN",
          "Copse",
          "Fairway",
          "KILN",
          "Ridley"
        ],
        "b3_title": "Partner-led, always",
        "b3_body": "Every client has a named partner and advisor. You’ll never be passed to a call centre.",
        "b4_title": "Your data, protected",
        "b4_body": "Bank-grade encryption, secure client portal and strict confidentiality on every file.",
        "b4_toggle": "Our standards",
        "b4_items": [
          "Professional indemnity insured",
          "GDPR-compliant client portal",
          "Two-factor access to all records",
          "Annual independent quality review"
        ]
      }
    },
    {
      "id": "press-azure-horizon-01-01",
      "content": {
        "headline": "As featured in",
        "items": [
          {
            "pub": "The Ledger",
            "title": "The small firms making accounting feel human again"
          },
          {
            "pub": "Workline",
            "title": "Why monthly advice beats the annual tax scramble"
          },
          {
            "pub": "Fieldnote",
            "title": "How a design studio grew profit without new clients"
          },
          {
            "pub": "The Ledger",
            "title": "Five questions to ask your accountant this year"
          }
        ]
      }
    },
    {
      "id": "footer-azure-horizon-01-01",
      "content": {
        "headline": "Let’s make your numbers work harder",
        "cta": "Book a consultation",
        "groups": [
          {
            "label": "Services",
            "links": [
              "Bookkeeping",
              "Tax",
              "Advisory",
              "Payroll"
            ]
          },
          {
            "label": "Firm",
            "links": [
              "About",
              "Partners",
              "Careers",
              "Contact"
            ]
          },
          {
            "label": "Resources",
            "links": [
              "Guides",
              "Tax calendar",
              "Client portal"
            ]
          },
          {
            "label": "Social",
            "links": [
              "LinkedIn",
              "Newsletter"
            ]
          }
        ]
      }
    }
  ]
}
```
