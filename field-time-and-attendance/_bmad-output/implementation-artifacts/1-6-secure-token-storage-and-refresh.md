---
story_id: "1-6"
epic: "1"
title: "Secure Token Storage and Refresh"
status: "ready-for-dev"
points: 3
complexity: "high"
sprint: 1
---

# Story 1.6: Secure Token Storage and Refresh

## User Story
As a mobile user, I want tokens stored securely on my device, so my credentials cannot be accessed by other apps or malware.

## Acceptance Criteria
- ✅ AccessToken in React Context (memory only)
- ✅ RefreshToken in react-native-keychain (encrypted)
- ✅ AccessToken cleared on app exit
- ✅ RefreshToken persists across app launches
- ✅ Automatic token refresh when expired
- ✅ No plaintext tokens in logs
- ✅ No tokens exposed in dev tools
- ✅ Keychain access encrypted by OS

## Technical Details

### Token Storage
- AccessToken: React Context (useAuthContext)
- RefreshToken: react-native-keychain
  - iOS: Keychain
  - Android: Keystore

### Refresh Flow
1. API returns 401 (AccessToken expired)
2. Client sends RefreshToken to /auth/refresh
3. Server issues new AccessToken
4. Client retries original request
5. No manual user action required

---

## Definition of Done
✅ Tokens stored securely
✅ Refresh flow working
✅ No plaintext leakage
✅ iOS and Android working

**Estimated Duration:** 3-4 hours
