<h1 align="center">
  <img alt="logo" src="./assets/icon.png" width="124px" style="border-radius:10px"/><br/>
Field Time &amp; Attendance — Mobile App</h1>

> React Native (Expo) mobile app for field crew time tracking. Based on [Obytes starter v9](https://starter.obytes.com).

## Prerequisites

- **Node.js 18+** — `node --version` to verify
- **pnpm** — `npm install -g pnpm`
- **EAS CLI** — `npm install -g eas-cli` (for iOS builds)
- **Expo Go** app on your iOS device, or Xcode with iOS Simulator
- [React Native dev environment](https://reactnative.dev/docs/environment-setup)
- [Watchman](https://facebook.github.io/watchman/docs/install#buildinstall) (macOS/Linux only)

## Setup

```sh
# 1. Clone and enter the directory
git clone https://github.com/nadeeshandevon/field-time-and-attendance
cd field-time-app

# 2. Install dependencies
pnpm install

# 3. Set up environment variables
cp .env.example .env
# Edit .env and set EXPO_PUBLIC_API_URL to the backend API URL

# 4. Start the development server
pnpm start
```

## Running the App

```sh
pnpm start          # Start Expo dev server (scan QR with Expo Go)
pnpm ios            # Run on iOS simulator (requires Xcode)
pnpm android        # Run on Android emulator
```

## Team Notes

- **Package manager:** pnpm only (`npm`/`yarn` blocked by `preinstall` hook)
- **Routing:** File-based via Expo Router — add screens to `src/app/`
- **State:** Zustand for UI state, React Query for server/offline state
- **Styling:** TailwindCSS classes via Uniwind — use `className` props, not `StyleSheet`
- **Storage:** MMKV for local storage, Keychain for JWT tokens
- **Forms:** TanStack Form + Zod (template default); `react-hook-form` also available
- **iOS only for MVP** — Android deferred post-MVP

## ✍️ Documentation

- [Rules and Conventions](https://starter.obytes.com/getting-started/rules-and-conventions/)
- [Project structure](https://starter.obytes.com/getting-started/project-structure)
- [Environment vars and config](https://starter.obytes.com/getting-started/environment-vars-config)
- [UI and Theming](https://starter.obytes.com/ui-and-theme/ui-theming)
- [Components](https://starter.obytes.com/ui-and-theme/components)
- [Forms](https://starter.obytes.com/ui-and-theme/Forms)
- [Data fetching](https://starter.obytes.com/guides/data-fetching)
- [Contribute to starter](https://starter.obytes.com/how-to-contribute/)
