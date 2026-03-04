# Project Scope

**Objective:** Mass extraction of web data from heavily protected targets (Cloudflare, Datadome) using a distributed fleet of low-cost VPS nodes.
**Constraints:** 
- Strict RAM limits per node (1-2 GB).
- High risk of IP/Account bans requiring automated identity rotation.
- Impossibility of manual SSH management for 100+ nodes.
**Solution:** A custom, procedural Python agent with a pull-based OTA update mechanism and centralized MySQL state management.