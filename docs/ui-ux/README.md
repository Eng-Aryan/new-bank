# Task 1: UI/UX and API contracts

| Deliverable | File |
|---|---|
| Information architecture map | [ia-map.png](ia-map.png) |
| Journey 1: register and set up 2FA | [flow-1-register.png](flow-1-register.png) |
| Journey 2: sign in | [flow-2-signin.png](flow-2-signin.png) |
| Journey 3: deposit / withdraw | [flow-3-funds.png](flow-3-funds.png) |
| Journey 4: send money | [flow-4-transfer.png](flow-4-transfer.png) |
| Wireframe: sign in, error banner | [wireframe-1-signin.png](wireframe-1-signin.png) |
| Wireframe: overview, page error banner | [wireframe-2-overview.png](wireframe-2-overview.png) |
| Wireframe: confirmation modals | [wireframe-3-modals.png](wireframe-3-modals.png) |
| Wireframe: transfer review | [wireframe-4-send.png](wireframe-4-send.png) |
| OpenAPI 3.0 specification | [../api/openapi.yaml](../api/openapi.yaml) (open it in https://editor.swagger.io) |

Sources: `*.dot` files (Graphviz, `dot -Tpng file.dot -o file.png`) and `tools/wireframes.py`.

## WCAG notes
Target: WCAG 2.1 level AA. These are design and code notes, **not a full audit**: test with a keyboard, a screen reader and axe or Lighthouse before claiming conformance.

| Criterion | What the app does |
|---|---|
| 1.1.1 Non-text content | Decorative icons are `aria-hidden`; icon buttons and charts have labels |
| 1.3.1 / 3.3.2 Labels | Form fields have labels |
| 1.4.3 Contrast | Light-mode success/error colours darkened to #047857 / #be123c |
| 2.1.1 Keyboard | Native buttons, links, inputs and `<dialog>` |
| 2.3.3 Reduced motion (AAA) | `prefers-reduced-motion` shortens animations |
| 2.4.1 Bypass blocks | "Skip to content" link |
| 2.4.7 Focus visible | Outline or ring on focus |
| 3.3.4 Error prevention (financial) | Transfer review step; modals for withdraw and destructive actions |
| 4.1.3 Status messages | `role="alert"` for errors, `role="status"` for success |

Open items: the 6-month chart shows exact values only on hover; verify contrast on the glass panels in all six themes.
