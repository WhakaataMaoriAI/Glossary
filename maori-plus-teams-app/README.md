# MĀORI+ Issue Reporter — Teams App Package

## Files in this package
- `manifest.json` — Teams app manifest (v1.17)
- `icon-color.png` — 192×192 brand icon (replace with proper icon)
- `icon-outline.png` — 32×32 outline icon (replace with proper icon)
- `maori-plus-issue-tracker.html` — The app tab (host this on your server)

## Deployment Steps

### 1. Register an Azure AD App
1. Go to portal.azure.com → Azure Active Directory → App Registrations → New
2. Name: "MĀORI+ Issue Reporter"
3. Supported account types: "Accounts in this org only"
4. Redirect URI: `https://YOUR_HOST/auth-end.html` (type: SPA)
5. Under API Permissions, add:
   - `User.Read` (Delegated)
   - `User.ReadBasic.All` (Delegated) — for reading other users' AD profiles
6. Under Expose an API:
   - Set Application ID URI: `api://YOUR_HOST/YOUR_CLIENT_ID`
   - Add scope: `access_as_user`
   - Add Teams as authorised client: `1fec8e78-bce4-4aaf-ab1b-5451cc387264` (Teams web)
   - And: `5e3ce6c0-2b1f-4285-8d4b-75ee78787346` (Teams desktop)
7. Note your **Client ID** and **Tenant ID**

### 2. Host the HTML file
- Host `maori-plus-issue-tracker.html` at `https://YOUR_HOST/`
- HTTPS is required — Teams will not load HTTP tabs
- Must be publicly accessible (or accessible within your tenant's network)
- Recommended: Azure Static Web Apps, SharePoint, or your own HTTPS server

### 3. Update manifest.json
Replace all instances of:
- `YOUR_HOST` → your actual hostname (e.g. `maori-issues.manaaki.nz`)
- `YOUR_AAD_APP_CLIENT_ID` → your Azure AD app's Client ID (GUID)

### 4. Update the HTML file
In `maori-plus-issue-tracker.html`, if you want SSO/Graph to work, add this
AFTER the Teams SDK script tag:
```html
<script>
  // Set your AAD Client ID here for SSO
  const AAD_CLIENT_ID = 'YOUR_AAD_APP_CLIENT_ID';
</script>
```
The `getTeamsToken()` function in the app already handles the rest.

### 5. Package and upload
```bash
# Zip just the three files (not the folder itself)
cd teams-package
zip maori-plus-teams-app.zip manifest.json icon-color.png icon-outline.png
```
Then in Teams Admin Centre (admin.teams.microsoft.com):
- Apps → Manage Apps → Upload new app → Upload the .zip

Or for testing in Teams client:
- Apps → Manage your apps → Upload a custom app → Upload the .zip

### 6. Admin role access
The app auto-detects admin users by job title (configurable in `applyTeamsRoleUI()`).
For proper group-based admin access, add a Graph call in `initTeams()` to check
membership of a specific AAD security group.

## How identity works
1. Teams SDK `app.getContext()` provides basic user info (UPN, display name, theme)
2. `authentication.getAuthToken()` performs silent SSO — no login prompt needed
3. The token is used to call Microsoft Graph `/me` for full profile (job title, dept, etc.)
4. Graph profile is merged into `TEAMS_CONTEXT` which drives the reporter identity
5. Falls back gracefully to context-only data if Graph call fails

## Theme support
The app responds to Teams theme changes (Default, Light, High Contrast) automatically
via `registerOnThemeChangeHandler`. CSS classes `teams-theme-default`, 
`teams-theme-light`, `teams-theme-contrast` are applied to `<body>`.

## Frame contexts supported
- `content` — standard tab (full layout with sidebar)
- `sidePanel` — meeting side panel (sidebar auto-hidden)
- `meetingStage` — meeting stage (full width)
- `task` — task module / dialog
