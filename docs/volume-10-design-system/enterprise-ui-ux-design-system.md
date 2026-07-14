# Volume 10: Enterprise UI/UX Design System

Version: 2.0 Enterprise Edition

## Section 1: Design Philosophy

### Design Goals

AlgoX AI UI should feel like a combination of:

- TradingView
- Linear
- Stripe Dashboard
- Vercel Dashboard
- Cursor IDE
- Bloomberg Terminal, simplified
- Apple Human Interface
- Notion

### Design Principles

- Clean
- Premium
- Fast
- Minimal
- Enterprise
- Data first
- Accessible
- White-label ready

## Section 2: Design Tokens

### Color Palette

Primary scale:

- Primary 50
- Primary 100
- Primary 200
- Primary 300
- Primary 400
- Primary 500: `#2563EB`
- Primary 600
- Primary 700
- Primary 800
- Primary 900

Semantic colors:

| Purpose | Color |
| --- | --- |
| Success | `#22C55E` |
| Danger | `#EF4444` |
| Warning | `#F59E0B` |
| Info | `#06B6D4` |
| Neutral | Slate 50-950 |

Surface colors:

| Surface | Color |
| --- | --- |
| App background | `#09090B` |
| Card | `#18181B` |
| Sidebar | `#111111` |
| Border | `#27272A` |

All colors must be exposed as design tokens.

## Section 3: Typography

Font family:

- Inter

Fallback:

- Verdana

Font scale:

- Display XL
- Display L
- Display M
- Heading XL
- Heading L
- Heading M
- Body L
- Body M
- Body S
- Caption
- Label
- Overline

Weights:

- 300
- 400
- 500
- 600
- 700

## Section 4: Spacing System

Base unit:

- 8px

Scale:

- 4
- 8
- 12
- 16
- 24
- 32
- 40
- 48
- 64
- 80
- 96

Nothing should use spacing outside the design system unless explicitly approved.

## Section 5: Border Radius

| Token | Value |
| --- | ---: |
| Small | 8 |
| Medium | 12 |
| Large | 16 |
| XL | 24 |
| 2XL | 32 |

## Section 6: Elevation System

Elevation levels:

- 0
- 1
- 2
- 3
- 4
- 5

Elevation applies to:

- Cards
- Dialogs
- Dropdowns
- Floating windows

## Section 7: Grid System

| Viewport | Grid |
| --- | --- |
| Desktop | 12 columns |
| Tablet | 8 columns |
| Mobile | 4 columns |

Maximum content width:

- 1440px

## Section 8: Responsive Breakpoints

Breakpoints:

- `xs`
- `sm`
- `md`
- `lg`
- `xl`
- `2xl`

Supported layouts:

- Desktop
- Tablet
- Mobile
- Ultra-wide

## Section 9: Icon System

Library:

- Lucide React

Sizes:

- 16
- 18
- 20
- 24
- 32

## Section 10: Layout System

Application layout:

```text
Top Bar
    |
    v
Sidebar
    |
    v
Content
    |
    v
Right Panel
    |
    v
Status Bar
```

Sidebar modes:

- Collapsible
- Pinned
- Floating

## Section 11: Navigation Standards

Main navigation:

- Dashboard
- Scanner
- Watchlists
- Charts
- Strategies
- Signals
- Orders
- Positions
- Paper Trading
- Live Trading
- Reports
- Analytics
- AI
- Notifications
- Settings
- Admin

Global search must always be available.

## Section 12: Component Library

Button variants:

- Primary
- Secondary
- Outline
- Ghost
- Link
- Danger
- Success

Input variants:

- Text
- Number
- Password
- OTP
- Search
- Currency
- Percentage

Core components:

- Cards
- Tables
- Charts
- Modals
- Drawers
- Tabs
- Tooltips
- Toasts
- Badges
- Avatars
- Breadcrumbs
- Pagination
- Stepper
- Accordion

## Section 13: Trading Components

Dedicated reusable trading components:

- Price card
- Signal card
- Order card
- Position card
- Trade card
- Scanner card
- Strategy card
- Risk meter
- Confidence meter
- PnL widget
- Market status widget
- Broker status widget
- Market data status widget

## Section 14: Chart Standards

Default library:

- TradingView Lightweight Charts

Required features:

- EMA 9
- EMA 15
- VWAP
- Volume
- Buy marker
- Sell marker
- Stop loss line
- Target line
- Trade history overlay
- Replay mode
- Multi-timeframe

## Section 15: Dashboard Layout

### Top Row

- Today's PnL
- Equity
- Available capital
- Win rate

### Second Row

- Active orders
- Open positions
- AI confidence
- Risk status

### Third Row

- Scanner progress
- Broker status
- Market status
- Notifications

## Section 16: Scanner Screen

### Layout

| Area | Content |
| --- | --- |
| Left | Filters |
| Center | Scanner table |
| Right | Signal details |
| Bottom | Scanner logs |

### Columns

- Symbol
- Company
- LTP
- Gap percentage
- EMA 9
- EMA 15
- Volume
- Strategy
- Confidence
- Status

## Section 17: Strategy Builder UI

### Visual Block Builder

Blocks:

- IF
- ELSE
- AND
- OR
- NOT
- EMA
- RSI
- VWAP
- MACD
- Volume
- Time
- Price
- Risk
- Variables

### Features

- Drag and drop
- Live validation
- Strategy preview
- Version history
- Clone
- Export
- Import

## Section 18: White Label Theme Engine

Each tenant can customize:

- Logo
- App name
- Favicon
- Primary color
- Accent color
- Typography
- Login background
- Dashboard welcome banner
- Email branding
- Notification templates

No code changes are required for tenant branding.

## Section 19: Accessibility Standards

Target:

- WCAG 2.2 ready

Support:

- Keyboard navigation
- Screen readers
- High contrast
- Reduced motion
- Focus indicators
- Adjustable font size
- Color-blind friendly charts

## Section 20: Motion Design

Animation duration:

| Speed | Duration |
| --- | --- |
| Fast | 150ms |
| Normal | 250ms |
| Slow | 350ms |

Use animations only to improve clarity, not as decoration.

## Section 21: Empty States

Every screen must define:

- Empty state
- Loading state
- Error state
- Offline state
- Maintenance state

Example:

```text
No signals found yet. Scanner is monitoring the market.
```

## Section 22: Notification Design

Types:

- Success
- Error
- Warning
- Information
- Trade executed
- Target hit
- Stop loss hit
- Broker disconnected
- Market data lost

Notifications should support in-app, Telegram, and future push channels.

## Section 23: Design QA Checklist

Every new screen must satisfy:

- Uses design tokens only.
- Responsive.
- Accessible.
- Keyboard friendly.
- Dark mode compatible.
- White-label compatible.
- Loading state present.
- Error state present.
- Empty state present.

## Section 24: Figma Structure

```text
AlgoX Design System
    |
    v
Foundations
    |
    v
Tokens
    |
    v
Components
    |
    v
Patterns
    |
    v
Templates
    |
    v
Screens
    |
    v
Prototypes
    |
    v
Developer Specs
```

One Figma file acts as the design source of truth.

## Section 25: Enterprise UX Improvements

### Workspace Customization

Users can create multiple dashboard layouts and switch between them instantly.

Examples:

- Intraday
- Analytics
- Paper Trading

### Command Palette

`Ctrl + K` opens a global command palette for navigation, actions, and search.

### Dockable Panels

Scanner, chart, orders, and positions can be rearranged and saved as layouts.

### Live Collaboration

Future capability:

- Admins can share layouts, watchlists, and strategy templates across teams.

### Personalization

Remember:

- Last opened screen
- Preferred theme
- Table column order
- Filters
- Chart layout
- Sidebar state

## Section 26: UI Performance Standards

Performance targets:

- First page load target: under 3 seconds
- Screen transition target: under 200ms
- WebSocket updates should not freeze the UI
- Virtualized tables for large datasets
- Lazy loading for non-critical modules
- Skeleton loaders instead of blocking spinners

## Section 27: Enterprise Acceptance Criteria

The design system is complete when:

- Every screen uses reusable components.
- No hardcoded colors or spacing exist.
- White-label branding works without UI changes.
- Dark and light themes share the same component system.
- Accessibility requirements are met.
- Trading workflows require minimal clicks.
- The UI scales from desktop to mobile without redesign.

