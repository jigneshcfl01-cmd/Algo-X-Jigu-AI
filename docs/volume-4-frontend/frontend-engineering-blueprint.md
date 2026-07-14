# Volume 4: Frontend Engineering Blueprint

Version: 1.0 Enterprise Edition

## Chapter 1: Frontend Vision

### Objective

Develop an enterprise-grade white label AI trading platform UI.

The frontend must be:

- Fast
- Responsive
- Modern
- Dark-theme-first
- Mobile friendly
- Desktop optimized
- White-label ready
- Multi-tenant ready
- AI ready

The user experience must make scanner monitoring, signal review, order execution, paper trading, live trading, reporting, and tenant branding easy to operate from a consistent interface.

## Chapter 2: Technology Stack

| Area | Technology |
| --- | --- |
| Framework | Next.js 15 |
| Language | TypeScript |
| Styling | Tailwind CSS |
| Components | shadcn/ui |
| Icons | Lucide React |
| Animations | Framer Motion |
| Charts | TradingView Lightweight Charts |
| Forms | React Hook Form |
| Validation | Zod |
| API state | TanStack Query |
| Client state | Zustand |

## Chapter 3: Design Language

### Theme

Default:

- Dark first

Future:

- Light
- Auto

### Color System

| Purpose | Color |
| --- | --- |
| Primary | Blue |
| Success | Green |
| Loss | Red |
| Warning | Orange |
| Info | Cyan |
| Background | `#09090B` |
| Card | `#18181B` |

### Layout System

- Radius: `16px`
- Spacing: 8px grid system
- Typography: clean, legible, trading-dashboard optimized
- Density: high information density without visual clutter
- Responsive behavior: desktop-first trading workflows with complete tablet and mobile support

## Chapter 4: Navigation

Primary navigation:

- Dashboard
- Scanner
- Watchlists
- Strategies
- Signals
- Orders
- Positions
- Paper Trading
- Real Trading
- Reports
- Analytics
- Notifications
- Settings
- Help

Navigation must remain consistent across tenant brands and user roles. Future modules must be addable without redesigning the navigation system.

## Chapter 5: Dashboard

### Widgets

- Market status
- Today's PnL
- Win rate
- Loss rate
- Capital used
- Available capital
- Open positions
- Running orders
- Paper balance
- Real balance
- Today's signals
- Scanner status
- Broker status
- Market data status
- AI confidence
- Risk status
- Telegram status
- WebSocket status

### Quick Actions

- Start scanner
- Stop scanner
- Switch to paper trading
- Switch to live trading
- Emergency stop
- Reconnect broker
- Reconnect market data
- Refresh watchlist

## Chapter 6: Scanner Screen

### Top Bar

- Scanner status
- Market status
- Current time
- Selected watchlist
- Filters
- Search

### Scanner Table Columns

- Symbol
- Company
- Sector
- Price
- Gap
- EMA9
- EMA15
- Trend
- Volume
- Strategy
- Confidence
- Status
- Buy action

### Filters

- Gap up
- Gap down
- EMA trend
- Volume
- Sector
- Price
- Market cap
- Strategy
- Risk

### Actions

- View chart
- Add to watchlist
- Paper trade
- Live trade
- Disable
- Export

## Chapter 7: Watchlists

### Default Watchlist

- NIFTY 500

### Future Watchlists

- F&O
- Custom
- Sector
- Imported

### Actions

- Create
- Import CSV
- Export CSV
- Enable
- Disable
- Delete

## Chapter 8: Chart Screen

### Layout

```text
Chart
  |
  v
Indicators
  |
  v
Signals
  |
  v
Orders
  |
  v
Positions
```

### Indicators

- EMA
- VWAP
- MACD
- RSI
- ATR
- Supertrend
- Volume
- ADX
- CPR

### Chart Actions

- Zoom
- Replay
- Fullscreen
- Paper trade
- Live trade
- Screenshot

## Chapter 9: Strategy Screen

### Default Strategies

- 1% Breakout
- EMA Pullback

Each built-in strategy must have a dedicated management screen.

### Custom Strategies

- Unlimited custom strategies, subject to tenant limits and system configuration

### Strategy Card

- Strategy name
- Version
- Status
- Signals
- Win rate
- Risk-reward ratio
- Paper mode availability
- Live mode availability
- Clone action
- Export action
- Delete action

## Chapter 10: No-Code Strategy Builder

### Logic Blocks

- IF
- AND
- OR
- NOT

### Supported Rule Inputs

- Indicators
- EMA
- VWAP
- MACD
- RSI
- ATR
- Volume
- ADX
- Price
- Candles
- Time
- Risk
- Orders

### Actions

- Save
- Clone
- Import
- Export
- Version
- Share
- Marketplace

The builder must create versioned strategies and must not bypass the strategy, risk, or execution engines.

## Chapter 11: Paper Trading

The paper trading module must be visually and functionally separated from live trading.

Required screens and sections:

- Dashboard
- Wallet
- Virtual balance
- Trades
- PnL
- Equity
- Analytics
- Reports
- Leaderboard

## Chapter 12: Real Trading

The real trading module must clearly communicate live capital risk.

Required sections:

- Current broker
- Capital
- Positions
- Orders
- PnL
- Reports
- Broker status

Live trading actions must be permission-controlled and must clearly indicate that real broker execution may occur.

## Chapter 13: Signals

### Signal Card

- Buy or sell direction
- Strategy
- Confidence
- Price
- Target
- Stop loss
- Risk
- Time
- Paper action
- Real action

Signals must link to strategy details, chart view, scanner context, and execution history where available.

## Chapter 14: Orders

### Columns

- Order ID
- Broker
- Type
- Quantity
- Price
- Stop loss
- Target
- PnL
- Status
- Created
- Updated

Orders must support filtering by broker, account, mode, status, strategy, and time range.

## Chapter 15: Positions

### Columns

- Position
- Broker
- Capital
- Leverage
- Current PnL
- Current price
- Entry
- Stop loss
- Target
- Exit
- Status

Positions must clearly distinguish paper positions from real positions.

## Chapter 16: Reports

Report types:

- Daily
- Weekly
- Monthly
- Yearly
- Strategy-wise
- Broker-wise
- Sector-wise
- Trade-wise

Export formats:

- CSV
- PDF

## Chapter 17: Analytics

Analytics widgets:

- Equity curve
- Drawdown
- Win rate
- Loss rate
- Heatmap
- Holding time
- Risk reward
- Capital usage
- Strategy comparison

Analytics should be derived from normalized trade, order, signal, and ledger data.

## Chapter 18: Notifications

Supported notification channels:

- Telegram
- WhatsApp
- Email
- Push
- In-app
- History

Notification preferences must be configurable per user and tenant.

## Chapter 19: Settings

Settings sections:

- General
- Broker
- Market data
- Scanner
- Strategy
- Risk
- Telegram
- Theme
- Language
- Timezone
- White label

Settings must be role-aware and permission-controlled.

## Chapter 20: White Label

Configurable brand elements:

- Logo
- Name
- Primary color
- Theme
- Fonts
- Email
- Domain
- Support number
- Telegram

White-label branding must be applied without code changes.

## Chapter 21: Admin Panel

Admin modules:

- Users
- Roles
- Permissions
- Scanner
- Strategies
- Brokers
- Market data
- Reports
- Logs
- License
- Feature flags
- White label

The admin panel must allow tenant-level management without exposing super admin controls.

## Chapter 22: Super Admin

Super admin has platform-level control over:

- Tenants
- Global feature flags
- System strategies
- Provider plugins
- Platform logs
- License configuration
- White label defaults
- Operational health

Super admin access must be strictly permission-controlled and audited.

## Chapter 23: Mobile

Supported layouts:

- Responsive
- Tablet
- Desktop
- Landscape
- Portrait

Mobile screens must prioritize monitoring, review, and emergency actions. Complex workflows such as strategy building can use simplified or guided layouts.

## Chapter 24: Component Library

Reusable components:

- Buttons
- Inputs
- Cards
- Tables
- Charts
- Dialogs
- Modals
- Dropdowns
- Sidebar
- Topbar
- Drawer
- Tabs
- Stepper
- Pagination

All frontend modules must be built from reusable components.

## Chapter 25: UX Rules

### Three-Click Rule

Every major action should be reachable within a maximum of three clicks wherever practical.

Priority actions:

- Start scanner
- Stop scanner
- View signal
- Place paper trade
- Place live trade
- Emergency stop
- View positions
- View orders
- Switch trading mode
- Open reports

## Chapter 26: Keyboard Shortcuts

| Shortcut | Action |
| --- | --- |
| `Ctrl + K` | Command search |
| `Ctrl + B` | Buy |
| `Ctrl + S` | Scanner |
| `Ctrl + P` | Paper trading |
| `Ctrl + L` | Live trading |
| `Ctrl + R` | Reports |

Keyboard shortcuts must respect focused inputs and must not trigger accidental live trading actions without confirmation where required.

## Chapter 27: Enterprise UI Improvements

### 1. Layout Builder

Users should be able to drag, resize, hide, and save dashboard widgets.

Multiple layouts can be created and switched instantly, such as:

- Trading
- Analytics
- Admin

### 2. Workspace Profiles

Users should be able to save complete workspaces, including:

- Selected watchlists
- Chart layouts
- Scanner filters
- Strategy settings

Example workspace profiles:

- Scalping Workspace
- Swing Workspace
- Paper Trading Workspace

### 3. Multi-Monitor Mode

The platform should support detachable panels as a future desktop or PWA enhancement.

Potential detachable panels:

- Charts
- Scanner
- Orders
- Positions

This allows traders to display important modules on separate monitors.

### 4. Accessibility

The platform should support:

- Keyboard navigation
- High-contrast mode
- Adjustable font size
- Screen-reader-friendly labels

Accessibility support helps make the platform usable for more traders and improves enterprise readiness.

### 5. System Health Dashboard

A dedicated system health dashboard should show:

- API latency
- Broker connection status
- Market data latency
- WebSocket health
- Queue size
- Background worker status
- Error rate
- Last successful scanner run

This helps users and administrators identify operational issues without checking logs.

## Chapter 28: Acceptance Criteria

The frontend architecture is complete when:

- White-label branding can be applied without code changes.
- Paper trading and live trading modes are clearly separated.
- The 1% Breakout and EMA Pullback strategies have dedicated management screens.
- The default NIFTY 500 watchlist is available.
- Scanner, charts, signals, orders, positions, and reports are connected through a consistent navigation system.
- The UI is responsive, dark-theme-first, and built entirely from reusable components.
- Future modules such as AI, Marketplace, additional brokers, and additional strategies can be added without redesigning the frontend.

