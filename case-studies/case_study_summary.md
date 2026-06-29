# Case Study: WannaCry Ransomware Attack (2017)

**Prepared by:** Harshit
**Task:** Week 1 – Task 4 | Cybersecurity Internship
**Date:** June 2025

---

## Overview

| Attribute | Details |
|-----------|---------|
| **Attack Name** | WannaCry Ransomware |
| **Date** | May 12–15, 2017 |
| **Type** | Ransomware / Cryptoworm |
| **Scale** | 200,000+ systems, 150 countries |
| **Estimated Damage** | $4–8 billion USD |
| **Key Exploit Used** | EternalBlue (NSA-developed, leaked by Shadow Brokers) |
| **Vulnerability** | CVE-2017-0144 – Microsoft SMBv1 protocol |

---

## 1. Background

WannaCry was a global ransomware cyberattack that began on May 12, 2017 and spread at an unprecedented speed — infecting over 200,000 computers across 150 countries in just four days. It targeted computers running unpatched versions of Microsoft Windows by exploiting a critical vulnerability in the SMBv1 (Server Message Block version 1) network protocol.

What made WannaCry especially dangerous was its **worm-like** behavior: unlike traditional ransomware that requires user interaction (such as clicking a malicious link), WannaCry could spread automatically from machine to machine across networks with no human action required.

---

## 2. Root Cause Analysis

### 2.1 The EternalBlue Exploit

The attack's primary weapon was **EternalBlue**, a powerful exploit originally developed by the United States National Security Agency (NSA). In April 2017, a hacker group called **The Shadow Brokers** leaked this tool publicly, making it available to any attacker.

EternalBlue exploited **CVE-2017-0144**, a critical remote code execution vulnerability in the **SMBv1 protocol** that Microsoft Windows uses for file sharing across networks. By sending specially crafted packets to port 445, an attacker could execute arbitrary code on vulnerable systems with no user interaction.

### 2.2 Microsoft's Patch Was Available — But Uninstalled

Microsoft had released a patch for this vulnerability (**MS17-010**) on **March 14, 2017** — nearly two months before the attack. However, millions of organizations had not applied the patch because:

- Systems were outdated (Windows XP, which Microsoft no longer officially supported)
- Patch management processes were slow or non-existent
- Critical systems (hospitals, factories) feared downtime from rebooting after updates
- Some organizations simply lacked awareness of the severity

### 2.3 Attack Chain

```
1. Scanner finds machine with port 445 open
       ↓
2. EternalBlue exploit sends malicious SMBv1 packet
       ↓
3. DoublePulsar backdoor installed on vulnerable machine
       ↓
4. WannaCry ransomware payload delivered and executed
       ↓
5. Files encrypted with RSA-2048 + AES-128 encryption
       ↓
6. Ransom note displayed — $300 in Bitcoin demanded
       ↓
7. Worm scanner activates — finds next vulnerable machine on network
       ↓
8. Cycle repeats across entire network and internet
```

---

## 3. Impact Analysis

### 3.1 Global Scale

| Region / Sector | Impact |
|----------------|--------|
| United Kingdom – NHS | 80 of 236 NHS trusts affected; 19,000 appointments cancelled; surgeries halted |
| Spain – Telefonica | Major telecom giant forced to shut down internal systems |
| Russia | Interior Ministry, Megafon telecom, and banks hit |
| Germany | Deutsche Bahn railway displays showed ransom notes |
| China | 29,000+ institutions affected including universities and government |
| USA | FedEx, Boeing manufacturing disrupted |

### 3.2 Financial Damage

- **Direct ransomware payments:** Estimated $130,000–$150,000 in Bitcoin collected
- **Recovery and downtime costs:** $4–8 billion globally (Cybersecurity Ventures estimate)
- **NHS UK alone:** £92 million in recovery costs and lost output

### 3.3 Human Impact

The NHS disruption was particularly alarming — a cyberattack had direct consequences on human lives:
- Cancer patients had chemotherapy delayed
- Ambulances were diverted due to A&E systems going offline
- Surgeries were cancelled across England and Scotland

---

## 4. How It Was Stopped

On May 12, 2017, a British security researcher known as **MalwareTech** (Marcus Hutchins) accidentally discovered a **"kill switch"** in WannaCry's code.

The malware was programmed to check if a specific domain (`iuqerfsodp9ifjaposdfjhgosurijfaewrwergwea.com`) was registered before encrypting files. If the domain existed, WannaCry would stop executing — likely an anti-sandbox mechanism.

Hutchins registered the domain for approximately **$10.69** — and the spread of WannaCry immediately halted worldwide.

However, variants without the kill switch continued to circulate, and hundreds of thousands of already-infected systems remained encrypted.

---

## 5. Attribution

The United States, United Kingdom, Australia, Canada, New Zealand, and Japan formally attributed WannaCry to **North Korea's Lazarus Group** — a state-sponsored hacking group — in December 2017. The attack is believed to have been motivated by financial gain to fund North Korea's government programs.

---

## 6. Lessons Learned

### Lesson 1: Patch Management is Non-Negotiable
The single most important lesson: **a patch was available for two months before the attack**. Organizations that had applied MS17-010 were completely unaffected. Patch management must be treated as a critical security process, not optional maintenance.

### Lesson 2: Legacy Systems Create Catastrophic Risk
Thousands of NHS computers ran Windows XP — an OS Microsoft stopped supporting in 2014. Running unsupported software creates permanent, unpatched vulnerabilities. Legacy system modernization must be a budget priority.

### Lesson 3: Network Segmentation Limits Blast Radius
WannaCry spread laterally across flat networks. Organizations with proper network segmentation (isolating critical systems from general networks) saw significantly reduced impact. Segmentation is a critical defense-in-depth control.

### Lesson 4: Offline Backups Defeat Ransomware
Organizations with recent, offline (air-gapped) backups were able to restore systems without paying the ransom. Backups are the most effective ransomware recovery tool — but only if they are tested, recent, and offline.

### Lesson 5: Government-Developed Exploits Are Dangerous
EternalBlue was an NSA tool that was stolen and leaked. The WannaCry attack sparked a global debate about whether intelligence agencies should hoard software vulnerabilities rather than disclosing them to vendors for patching. The attack demonstrated the catastrophic consequences of weaponized vulnerabilities falling into the wrong hands.

### Lesson 6: Cybersecurity is a Public Safety Issue
When hospital systems go offline and surgeries are cancelled, cybersecurity becomes a matter of life and death. Critical infrastructure security must be treated with the same urgency as physical security.

---

## 7. Summary

WannaCry stands as one of the most consequential cyberattacks in history — not because of its technical sophistication, but because of its devastating real-world impact and the uncomfortable truths it revealed about organizational cyber hygiene.

The attack was entirely preventable. A two-month-old patch, proper network segmentation, and regular backups would have stopped WannaCry in its tracks. Instead, the world learned an expensive lesson about the cost of deferred security maintenance.

For any cybersecurity professional, WannaCry is the definitive case study in why **vulnerability management, patch discipline, and defense-in-depth** are not optional — they are the foundation of every organization's survival in the digital age.

---

*Case study prepared as part of Cybersecurity Internship – Week 1, Task 4*
*Sources: NCSC UK, NHS Digital, US-CERT, Malwarebytes Threat Report, Cybersecurity Ventures*
