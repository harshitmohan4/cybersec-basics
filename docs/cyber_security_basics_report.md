# Cyber Security Basics Report

**Author:** Harshit
**Program:** MCA – Cybersecurity Specialization, Jain University Bangalore
**Task:** Week 1 – Task 4 | Cybersecurity Internship
**Date:** June 2025

---

## Table of Contents

1. [What is Cyber Security?](#1-what-is-cyber-security)
2. [The CIA Triad](#2-the-cia-triad)
3. [Common Cyber Attack Types](#3-common-cyber-attack-types)
4. [Attack Vectors](#4-attack-vectors)
5. [Real-World Impact of Cyber Attacks](#5-real-world-impact-of-cyber-attacks)
6. [Basic Cyber Hygiene Practices](#6-basic-cyber-hygiene-practices)
7. [Defensive Mindset in Cyber Security](#7-defensive-mindset-in-cyber-security)
8. [Conclusion](#8-conclusion)

---

## 1. What is Cyber Security?

Cyber security is the practice of protecting systems, networks, programs, and data from digital attacks, unauthorized access, damage, or theft. As the world becomes increasingly dependent on digital infrastructure — from banking and healthcare to communication and national defense — cyber security has become one of the most critical fields in technology.

Cyber security encompasses several domains:

- **Network Security** – Protecting the integrity and usability of network infrastructure
- **Application Security** – Securing software and apps from threats during development and deployment
- **Information Security** – Protecting the confidentiality and integrity of data
- **Operational Security** – Processes and decisions for handling and protecting data assets
- **End-User Security** – Educating individuals against social engineering and unsafe behavior
- **Disaster Recovery** – Policies to respond to and recover from cyber incidents

### Why Cyber Security Matters

According to IBM's Cost of a Data Breach Report 2023, the average cost of a data breach globally is **$4.45 million**. Cyber attacks have disrupted hospitals, shut down pipelines, compromised elections, and stolen the personal data of billions of people. Cyber security professionals are the last line of defense against these threats.

---

## 2. The CIA Triad

The CIA Triad is the foundational model for information security. Every security policy, control, and decision in cyber security is evaluated against these three principles:

### 2.1 Confidentiality

**Definition:** Ensuring that information is accessible only to those authorized to access it.

**Goal:** Prevent unauthorized disclosure of sensitive data.

**Examples of threats:**
- Eavesdropping on unencrypted network traffic
- Credential theft allowing access to private data
- Insider threat leaking confidential files

**Controls:**
- Data encryption (AES-256 for data at rest, TLS for data in transit)
- Role-based access control (RBAC)
- Multi-factor authentication (MFA)
- Data classification policies

---

### 2.2 Integrity

**Definition:** Ensuring that information is accurate, complete, and has not been tampered with by unauthorized parties.

**Goal:** Prevent unauthorized modification of data.

**Examples of threats:**
- SQL injection altering database records
- Man-in-the-middle attack modifying transmitted data
- Malware corrupting or encrypting files

**Controls:**
- Cryptographic hashing (SHA-256) to verify file integrity
- Digital signatures for documents and code
- Audit logging and change detection systems
- Input validation to prevent injection attacks

---

### 2.3 Availability

**Definition:** Ensuring that systems and data are accessible to authorized users when needed.

**Goal:** Prevent disruption of services.

**Examples of threats:**
- Distributed Denial of Service (DDoS) attacks overwhelming servers
- Ransomware encrypting systems and demanding payment
- Hardware failure or natural disaster destroying data centers

**Controls:**
- Redundant systems and load balancing
- Regular data backups (3-2-1 rule: 3 copies, 2 media, 1 offsite)
- DDoS mitigation services (Cloudflare, AWS Shield)
- Disaster recovery and business continuity planning

---

### CIA Triad Summary Table

| Principle | Goal | Threat Example | Control Example |
|-----------|------|---------------|----------------|
| Confidentiality | Prevent unauthorized access | Credential theft | Encryption + MFA |
| Integrity | Prevent unauthorized modification | SQL Injection | Hashing + Input validation |
| Availability | Prevent service disruption | DDoS / Ransomware | Backups + Redundancy |

---

## 3. Common Cyber Attack Types

### 3.1 Phishing

**What it is:** A social engineering attack where attackers impersonate trusted entities (banks, companies, colleagues) via email, SMS, or fake websites to trick users into revealing credentials or clicking malicious links.

**How it works:**
1. Attacker crafts a convincing email appearing to be from a legitimate source
2. Email contains a link to a fake login page or malicious attachment
3. Victim enters credentials or downloads malware
4. Attacker gains access to accounts or systems

**Variants:**
- **Spear Phishing** – Targeted at a specific individual with personalized content
- **Whaling** – Targets senior executives (CEO, CFO)
- **Smishing** – Phishing via SMS
- **Vishing** – Phishing via voice/phone calls

**Real-world scale:** Google and Facebook lost a combined **$100 million** to a single spear phishing campaign between 2013–2015.

**Prevention:** Email authentication (SPF/DKIM/DMARC), security awareness training, link verification, MFA.

---

### 3.2 Malware

**What it is:** Malicious software designed to damage, disrupt, or gain unauthorized access to systems. "Malware" is an umbrella term covering many subtypes.

**Subtypes:**

| Type | Description | Example |
|------|-------------|---------|
| Virus | Attaches to legitimate files; spreads when file is shared | ILOVEYOU (2000) |
| Worm | Self-replicates across networks without user action | WannaCry (2017) |
| Trojan | Disguised as legitimate software | Zeus banking trojan |
| Ransomware | Encrypts files and demands payment | LockBit, REvil |
| Spyware | Silently monitors and exfiltrates data | FinFisher |
| Adware | Displays unwanted ads; may track behavior | Various |
| Rootkit | Hides malware presence from OS and AV tools | Stuxnet |

**Prevention:** Antivirus/EDR software, OS patching, no pirated software, email attachment filtering.

---

### 3.3 Ransomware

**What it is:** A form of malware that encrypts the victim's files or locks their system, then demands a ransom (usually in cryptocurrency) for the decryption key.

**Attack flow:**
1. Initial access via phishing email or exploit kit
2. Malware deploys and moves laterally across the network
3. Files are encrypted with a key only the attacker holds
4. Ransom note displayed with payment instructions
5. Victim pays (or doesn't) — data may or may not be recovered

**Impact:** Ransomware attacks cost businesses globally over **$20 billion in 2021** (Cybersecurity Ventures).

**Notable attacks:** WannaCry (2017), NotPetya (2017), Colonial Pipeline (2021), NHS attack (2017).

**Prevention:** Regular offline backups, patch management, network segmentation, endpoint detection and response (EDR).

---

### 3.4 Brute Force Attack

**What it is:** An automated attack that tries every possible password combination until the correct one is found.

**Variants:**
- **Simple Brute Force** – Tries all possible character combinations
- **Dictionary Attack** – Uses a wordlist of common passwords
- **Credential Stuffing** – Uses leaked username/password pairs from other breaches
- **Password Spraying** – Tries one common password across many accounts (avoids lockout)

**Prevention:** Strong passwords (12+ chars), account lockout policies, MFA, rate limiting, CAPTCHA.

---

### 3.5 Social Engineering

**What it is:** Psychological manipulation of people into performing actions or revealing confidential information. Exploits human trust rather than technical vulnerabilities.

**Techniques:**
- **Pretexting** – Creating a fabricated scenario to extract information (e.g., posing as IT support)
- **Baiting** – Leaving infected USB drives in public places
- **Quid Pro Quo** – Offering a service in exchange for information
- **Tailgating** – Following an authorized person into a restricted area

**Why it works:** Humans are often the weakest link in security. Even technically strong systems can be compromised through employee manipulation.

**Prevention:** Security awareness training, verification protocols, clear data-handling policies, zero-trust culture.

---

## 4. Attack Vectors

An **attack vector** is the path or method an attacker uses to gain unauthorized access to a system.

| Attack Vector | Description | Example |
|--------------|-------------|---------|
| Email | Phishing attachments and malicious links | Spear phishing |
| Web Application | Exploiting vulnerable input fields | SQL injection, XSS |
| Network | Intercepting or disrupting traffic | MitM, DDoS |
| Removable Media | Infected USB drives | Stuxnet spread via USB |
| Supply Chain | Compromising trusted third-party software | SolarWinds attack |
| Physical | Unauthorized physical access to systems | Tailgating, hardware implants |
| Social Engineering | Manipulating people | Pretexting, vishing |
| Insider Threat | Malicious or negligent employee action | Credential misuse |

---

## 5. Real-World Impact of Cyber Attacks

### 5.1 WannaCry Ransomware (2017)
- **Impact:** 200,000+ systems in 150 countries infected in 4 days
- **Damage:** $4–8 billion estimated losses; NHS UK paralyzed, halting surgeries
- **Root cause:** Unpatched Windows systems vulnerable to EternalBlue exploit
- **Lesson:** Patch management is non-negotiable *(Full analysis in case-studies/)*

### 5.2 Equifax Data Breach (2017)
- **Impact:** 147 million Americans' personal data exposed (SSN, DOB, addresses)
- **Root cause:** Unpatched Apache Struts vulnerability (CVE-2017-5638)
- **Lesson:** Third-party software must be monitored and patched promptly

### 5.3 SolarWinds Supply Chain Attack (2020)
- **Impact:** 18,000 organizations affected including US government agencies
- **Root cause:** Malicious code injected into SolarWinds Orion software update
- **Lesson:** Even trusted software updates can be weaponized; zero-trust is essential

---

## 6. Basic Cyber Hygiene Practices

Cyber hygiene refers to the routine practices that individuals and organizations should follow to maintain digital health and security.

### 6.1 Password Security
- Use passwords of 12+ characters with mixed types (upper, lower, digit, symbol)
- Never reuse passwords across different accounts
- Use a password manager (Bitwarden, 1Password) to generate and store unique passwords
- Change default passwords on all devices immediately

### 6.2 Multi-Factor Authentication (MFA)
- Enable MFA on all accounts, especially email, banking, and work accounts
- Prefer authenticator apps (Google Authenticator, Authy) over SMS-based OTP
- Consider hardware keys (YubiKey) for high-value accounts

### 6.3 Software Updates & Patching
- Enable automatic updates for OS and applications
- Update browsers and browser plugins regularly
- Remove unused software to reduce attack surface

### 6.4 Safe Browsing
- Look for HTTPS (padlock icon) before entering any sensitive data
- Avoid clicking links in unsolicited emails — navigate directly to websites
- Use a reputable ad-blocker to reduce malvertising risk
- Avoid using public Wi-Fi for sensitive tasks; use a VPN if necessary

### 6.5 Data Backup
- Follow the 3-2-1 backup rule: 3 copies, 2 different media types, 1 offsite
- Test backups regularly to ensure they can actually be restored
- Keep at least one backup offline (disconnected from the internet)

### 6.6 Device Security
- Lock screens with strong PINs or biometric authentication
- Enable full-disk encryption (BitLocker for Windows, FileVault for Mac)
- Use a VPN on untrusted networks
- Enable remote wipe capability on mobile devices

---

## 7. Defensive Mindset in Cyber Security

A defensive mindset means thinking like an attacker to build better defenses. Key principles:

**Assume Breach:** Design systems assuming they will be compromised. Focus on detection and response, not just prevention.

**Least Privilege:** Give users and systems only the minimum permissions they need. Reduces blast radius if compromised.

**Defense in Depth:** Layer multiple security controls so that if one fails, others remain. No single point of failure.

**Zero Trust:** "Never trust, always verify." Authenticate and authorize every user and device on every request, regardless of network location.

**Security by Design:** Build security into systems from the start, not as an afterthought.

**Continuous Monitoring:** Threats evolve constantly. Logging, alerting, and regular auditing are essential for catching incidents early.

---

## 8. Conclusion

Cyber security is not just a technical discipline — it is a mindset and a continuous practice. The CIA Triad provides the philosophical foundation, while an understanding of real-world attack types (phishing, malware, ransomware, brute force, social engineering) equips security professionals to identify and counter threats effectively.

The key takeaways from this foundational research are:

- The **CIA Triad** (Confidentiality, Integrity, Availability) guides every security decision
- **Humans remain the weakest link** — phishing and social engineering are the most successful attack vectors
- **Patching and updates** are the single most impactful preventive control, as proven by WannaCry and Equifax
- **MFA and strong passwords** can prevent the majority of account-based attacks
- A **defensive mindset** — assuming breach, least privilege, and zero trust — is essential for modern security

Security awareness is the first step toward a safer digital world.

---

*Report prepared as part of Cybersecurity Internship – Week 1, Task 4*
*References: OWASP, NIST, IBM Cost of Data Breach Report 2023, Cybersecurity Ventures 2023*
