# Changelog

## [0.4.0] - Desktop GUI, NLP Command Bar & Financial Modules

### Added
- Desktop GUI with login and registration, sidebar navigation across dashboard, crypto, loans, and earn screens, username display and logout controls, balance cards, and toast notifications.
- Fiat dashboard with PKR and USD balance cards, reverse-chronological transaction cards, natural-language command bar, and screens for deposit, withdrawal, transfer, and fiat-to-crypto or crypto-to-fiat conversion.
- Crypto dashboard with BTC, ETH, and SOL balance cards, reverse-chronological transaction cards, natural-language command bar, wallet address copy, send (with gas fee), and staking.
- Earn screen combining staked crypto management (staking and unstaking), fiat savings deposits and withdrawals, and reward points redemption to PKR.
- PKR loan borrowing and repayment with 13% hard-coded interest, daily overdue interest accrual, borrowing limits, minimum term validation, and active loan cards with payback functionality.
- Fiat savings transfers between main PKR and USD balances and savings holdings with transaction logging.
- Reward points earning on PKR deposits and outgoing transfers, and point redemption to PKR.
- Crypto unstaking back to available wallet balances and crypto-fiat conversions using live market and exchange rates.
- Natural-language command bar with edit-distance spell correction and command execution for transfers, deposits, withdrawals, staking, unstaking, savings, loans, repayments, redemptions, and conversions.

### Changed
- Standardised transaction logging across loan requests and repayments.
- Replaced action buttons with icon buttons.
- Update to transactions history list UI.

### Fixed
- Routed app startup to authentication first and loaded the main app shell only after login.
- Passed the active database state when awarding points to prevent stale data overwrites.
- Added fallback handling for failed or missing exchange rate data, and restricted deposit and withdrawal commands to fiat currencies.

## [0.3.0] - Core Backend Update

### Added
- Fiat deposit, withdrawal, and fund transfer features.
- Fiat balance updates and transaction logging into the database.

### Changed
- Standardised fiat account operations around the updated, unified database schema.

### Removed
- Legacy database.

## [0.2.0] - Core Backend

### Added
- System-wide liquidity aggregation, chronologically sorted fiat and crypto transaction history, and password-sanitised user lookup for admin panel.
- User registration and login with SHA-256 password hashing, input length validation, and automatic database record population.
- Live USD cryptocurrency pricing via CoinGecko (BTC, ETH, SOL), live fiat exchange rates via ExchangeRate-API, and fiat-to-crypto currency conversion with transaction logging.
- JSON database loading and saving functionality paired with a structured user schema template.
- Cryptocurrency asset transfer logic with self-transfer and negative gas fee validation, ETH gas fee deduction, and dual-sided sender and receiver transaction logging.
- Cryptocurrency asset staking with balance migration to staked holdings and recursive daily compound yield calculation.
- 12-word seed phrase generation and deterministic SHA-256 wallet address derivation.

### Changed
- Split the user database schema into dedicated fiat (balances and transactions) and crypto wallet (address, available assets, staked assets, and transactions) sections.
- Modularised exchange rate fetching into a standalone service and replaced early database prototypes with a portable JSON schema template.

### Security
- Externalized private API keys out of the exchange rate service into an untracked local configuration file backed by an example template.
- Stripped password hashes from user records in admin panel queries prior to UI exposure.

## [0.1.0] - Initial Setup
- Initialised project