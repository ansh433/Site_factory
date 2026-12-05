# Demo: agency-premium

- Theme: `dawn-ridge-01` (all primitives from `azure-horizon-01`)
- Vertical: `agency` · tone: `premium`
- Brand (invented): Fieldwork
- Build: `python3 tools/compose.py demos/agency-premium`

```json
{
  "title": "Fieldwork — a strategy and delivery studio",
  "description": "Fieldwork: a senior strategy, design and delivery studio that embeds with your team.",
  "tokens": "dawn-ridge",
  "images_from": "azure-horizon-01",
  "global": {
    "brand": "Fieldwork"
  },
  "sections": [
    {
      "id": "nav-azure-horizon-01-01",
      "content": {
        "links": [
          {
            "label": "Capabilities",
            "href": "#platform"
          },
          {
            "label": "Approach",
            "href": "#process"
          },
          {
            "label": "Sectors",
            "href": "#industries"
          },
          {
            "label": "Work",
            "href": "#results"
          },
          {
            "label": "Studio",
            "href": "#trust"
          }
        ],
        "cta": "Start a project"
      }
    },
    {
      "id": "hero-azure-horizon-01-01",
      "content": {
        "headline": "Strategy that ships, from a studio that stays",
        "sub": "Fieldwork is a senior team of strategists, designers and engineers who embed with you and deliver measurable change in weeks.",
        "cta": "Start a project",
        "link": "Our approach",
        "proof": "Partner to 90+ ambitious brands"
      }
    },
    {
      "id": "manifesto-azure-horizon-01-01",
      "content": {
        "p1": [
          {
            "t": "Most agencies hand over a deck and leave.",
            "cls": "soft"
          },
          {
            "t": "We stay and build it with you,",
            "cls": "em"
          },
          {
            "t": "inside your team, in your tools,",
            "cls": "soft"
          },
          {
            "t": "measured by your results.",
            "cls": "em"
          }
        ],
        "p2": [
          {
            "t": "No junior handoffs.",
            "cls": "em"
          },
          {
            "t": "No vanity metrics. Just senior people and visible progress",
            "cls": "soft"
          },
          {
            "t": "you can count on.",
            "cls": "em"
          }
        ]
      }
    },
    {
      "id": "features-azure-horizon-01-01",
      "content": {
        "headline": "One senior team across strategy, design and delivery",
        "lead": "Four capabilities that work as one, so nothing gets lost between the idea and the launch.",
        "link": "See capability",
        "c1_window": "Sprint board",
        "c1_eyebrow": "Delivery",
        "c1_title": "Weekly sprints you can see",
        "c1_body": "Every task, owner and deadline in the open — shipped on a steady weekly rhythm.",
        "c1_rows": [
          {
            "label": "Homepage redesign",
            "meta": "Sprint 4",
            "pill_a": "Review",
            "pill_b": "Shipped"
          },
          {
            "label": "Checkout flow",
            "meta": "Sprint 4",
            "pill_a": "Building",
            "pill_b": "Shipped"
          },
          {
            "label": "Brand guidelines",
            "meta": "v2",
            "pill_a": "Draft",
            "pill_b": "Approved"
          }
        ],
        "c2_window": "Launch dashboard",
        "c2_eyebrow": "Growth",
        "c2_title": "Results tracked from day one",
        "c2_body": "We agree the numbers that matter before we start, then report against them every week.",
        "c2_label": "Conversion rate",
        "c2_from": "2.1",
        "c2_to": "3.4",
        "c2_strip": [
          {
            "k": "CAC",
            "v": "−18%"
          },
          {
            "k": "AOV",
            "v": "+9%"
          }
        ],
        "c3_eyebrow": "Strategy",
        "c3_title": "Briefs turned into clear plans",
        "c3_body": "Share the challenge in your own words. We come back with a focused plan and a first sprint.",
        "c3_hint": "Share your brief",
        "c3_prompts": "We need to relaunch our brand before the autumn sales season|Our signup flow loses half of new visitors at step two|Help us plan a new product line for a younger audience",
        "c4_window": "Launch checklist",
        "c4_eyebrow": "Brand & design",
        "c4_title": "Craft that holds up at launch",
        "c4_body": "Identity, product and campaign design built as one system, signed off at every milestone.",
        "c4_items": [
          "Discovery workshop",
          "Concept routes approved",
          "Design system built",
          "Launch and measure"
        ]
      }
    },
    {
      "id": "process-azure-horizon-01-01",
      "content": {
        "headline": "Three phases, one accountable team",
        "steps": [
          {
            "n": "01",
            "icon": "i_layers",
            "title": "Discover",
            "body": "Two weeks with your people, customers and data to find the opportunity worth chasing."
          },
          {
            "n": "02",
            "icon": "i_flow",
            "title": "Build",
            "body": "Weekly sprints that ship real work — design, code and content — alongside your team."
          },
          {
            "n": "03",
            "icon": "i_spark",
            "title": "Grow",
            "body": "We measure, learn and iterate until the results are proven and your team owns them."
          }
        ]
      }
    },
    {
      "id": "directory-azure-horizon-01-01",
      "content": {
        "intro": "Selected sectors where we’ve done our best work.",
        "items": [
          "Consumer brands",
          "Financial services",
          "Health & wellbeing",
          "Hospitality & travel",
          "Education",
          "Climate & energy",
          "Not-for-profit"
        ]
      }
    },
    {
      "id": "case-study-azure-horizon-01-01",
      "content": {
        "label": "Selected work",
        "site": "Aster Goods · DTC homeware",
        "site_meta": "Relaunch · 10 weeks",
        "site_alt": "Modern studio building at morning",
        "slots": [
          {
            "time": "Weeks 1–2",
            "what": "Discovery and research",
            "count": "40 interviews"
          },
          {
            "time": "Weeks 3–8",
            "what": "Brand and site rebuild",
            "count": "6 sprints"
          },
          {
            "time": "Weeks 9–10",
            "what": "Launch and optimise",
            "count": "12 tests"
          }
        ],
        "kpi": "+62%",
        "kpi_label": "Online conversion rate",
        "subs": [
          {
            "v": "−18%",
            "k": "Acquisition cost"
          },
          {
            "v": "10 wks",
            "k": "Time to launch"
          }
        ],
        "outcome": "Aster Goods relaunched in ten weeks and grew conversion by 62%",
        "note": "Measured over the 60 days after launch against the same period the previous year.",
        "button": "View the project"
      }
    },
    {
      "id": "credibility-azure-horizon-01-01",
      "content": {
        "focal": "14 years",
        "headline_rest": "of senior-only teams and work that lasts beyond launch.",
        "cta": "Meet the studio",
        "b1_title": "Recognised by our peers",
        "b1_marks": [
          "Studio of the year",
          "Design prize",
          "Craft award",
          "Site of the day",
          "Brand prize",
          "Jury pick"
        ],
        "b2_title": "Trusted by ambitious brands",
        "b2_marks": [
          "Aster",
          "HOLM",
          "Juniper",
          "Ostrava",
          "PEAK",
          "Lumen"
        ],
        "b3_title": "Senior people only",
        "b3_body": "Everyone on your project has at least ten years of experience. No juniors learning on your budget.",
        "b4_title": "Built to hand over",
        "b4_body": "Documented systems, training and clean code, so your team can run with it on day one.",
        "b4_toggle": "What you receive",
        "b4_items": [
          "Full design system and source files",
          "Documented, tested code",
          "Team training sessions",
          "90 days of post-launch support"
        ]
      }
    },
    {
      "id": "press-azure-horizon-01-01",
      "content": {
        "headline": "Recent press",
        "items": [
          {
            "pub": "The Ledger",
            "title": "The studios proving agencies can still move fast"
          },
          {
            "pub": "Workline",
            "title": "Inside a ten-week brand relaunch"
          },
          {
            "pub": "Fieldnote",
            "title": "Why senior-only teams are making a comeback"
          },
          {
            "pub": "The Ledger",
            "title": "Design that sells: lessons from DTC relaunches"
          }
        ]
      }
    },
    {
      "id": "footer-azure-horizon-01-01",
      "content": {
        "headline": "Have a project in mind? Let’s talk.",
        "cta": "Start a project",
        "groups": [
          {
            "label": "Capabilities",
            "links": [
              "Strategy",
              "Brand & design",
              "Delivery",
              "Growth"
            ]
          },
          {
            "label": "Studio",
            "links": [
              "About",
              "Team",
              "Careers",
              "Contact"
            ]
          },
          {
            "label": "Work",
            "links": [
              "Case studies",
              "Journal",
              "Press"
            ]
          },
          {
            "label": "Social",
            "links": [
              "Instagram",
              "LinkedIn"
            ]
          }
        ]
      }
    }
  ]
}
```
