from pathlib import Path
out = Path('output')
out.mkdir(exist_ok=True)
html = '''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Annapurna Bommakanti | Resume</title>
  <link rel="stylesheet" href="styles.css" />
</head>
<body>
  <div class="wrap">
    <div class="card">
      <header>
        <div class="toprow">
          <div>
            <h1>Annapurna Bommakanti</h1>
            <div class="subtitle">Technical Architect & Manager | Product Owner | Scrum Master</div>
          </div>
          <a class="btn" href="Annapurna_Resume_Concise.pdf" download>Download PDF</a>
        </div>
        <div class="contact">
          <span class="pill">Carmel, IN</span>
          <span class="pill">914-424-3932</span>
          <span class="pill">mail2annapurna2023@gmail.com</span>
        </div>
      </header>

      <main>
        <section>
          <h2>Summary</h2>
          <p>Technical Architect and Manager with 18+ years in embedded systems, IoT, and HVAC solutions. Proven in leading engineering teams, driving product roadmaps as Product Owner, and facilitating Agile delivery as Scrum Master. Expertise includes firmware, Linux BSP, wireless technologies, cloud platforms, and cybersecurity.</p>
        </section>

        <section>
          <h2>Experience</h2>
          <div class="job">
            <div class="jobhead"><div><span class="role">Technical Architect / Technical Manager | Product Owner | Scrum Master</span> <span class="org">— Carrier Corporation HVAC</span></div><div class="meta">07/2023 – Present | Indianapolis, IN</div></div>
            <ul>
              <li>Lead a cross-functional firmware engineering team delivering Smart Thermostat and HVAC control products for 400,000+ consumers.</li>
              <li>Define product vision, create and prioritize epics and user stories in Jira and Azure DevOps, and align stakeholders across engineering, marketing, and operations.</li>
              <li>Facilitate sprint planning, daily stand-ups, reviews, and retrospectives while removing impediments and improving team velocity.</li>
              <li>Drive CI/CD adoption, AI-assisted code reviews, SCM migration from IBM RTC to GitHub/Jira, and AWS cloud implementation.</li>
            </ul>
          </div>
          <div class="job">
            <div class="jobhead"><div><span class="role">Sr. Technical Specialist | Scrum Master</span> <span class="org">— Carrier Technologies India Ltd</span></div><div class="meta">08/2018 – 07/2023 | Hyderabad, India</div></div>
            <ul>
              <li>Led design and delivery of Linux BSP platforms for embedded HVAC, fire-security, and refrigeration products.</li>
              <li>Implemented Linux hardening, IPv6/L3 networking, and Wi-Fi/BLE/LoRa integration.</li>
              <li>Managed cross-functional teams and stakeholder coordination, receiving a Leadership Award for consecutive on-time deliverables.</li>
            </ul>
          </div>
          <div class="job">
            <div class="jobhead"><div><span class="role">Technical Lead</span> <span class="org">— Tata Consultancy Services</span></div><div class="meta">09/2015 – 08/2018 | Hyderabad, India</div></div>
            <ul><li>Led proof-of-concept development and team management for 4G, 5G, Wi-Fi, and LoRa wireless technologies.</li></ul>
          </div>
          <div class="job">
            <div class="jobhead"><div><span class="role">Senior Member Technical Staff</span> <span class="org">— MARS Telecom Systems Pvt. Ltd</span></div><div class="meta">01/2012 – 09/2015 | Hyderabad, India</div></div>
            <ul><li>Developed router software on Linux for Netgear products and middleware for WLAN/SNMP on Cable Gateway platforms.</li></ul>
          </div>
          <div class="job">
            <div class="jobhead"><div><span class="role">Software Engineer</span> <span class="org">— Microsemi Corporation (Vitesse Semiconductors)</span></div><div class="meta">07/2009 – 09/2011 | Hyderabad, India</div></div>
            <ul><li>Built L2 protocol components on eCos for network switches and created a Network Traffic Generator tool.</li></ul>
          </div>
          <div class="job">
            <div class="jobhead"><div><span class="role">Sr. Software Engineer</span> <span class="org">— Value Labs Pvt Ltd</span></div><div class="meta">06/2005 – 06/2009 | Hyderabad, India</div></div>
            <ul><li>Developed Linux device drivers and audio middleware for infotainment systems.</li></ul>
          </div>
        </section>

        <section>
          <h2>Certifications</h2>
          <div class="grid">
            <div class="box">Project Management Professional (PMP) — PMI</div>
            <div class="box">AWS Certified Solutions Architect — Associate</div>
            <div class="box">Certified SAFe Product Owner / Product Manager (POPM)</div>
            <div class="box">Certified Professional Scrum Master (PSM I)</div>
            <div class="box">Global Leadership Certification</div>
            <div class="box">Executive Certificate in Product Management</div>
          </div>
        </section>

        <section>
          <h2>Awards</h2>
          <p>Leadership Award, Milestone Awards, Stallion Awards, and Performance Recognition Awards.</p>
        </section>

        <section>
          <h2>Technical Skills</h2>
          <div class="skills">
            <span class="tag">Agile / Scrum / Product Ownership</span>
            <span class="tag">AWS Cloud</span>
            <span class="tag">Azure DevOps</span>
            <span class="tag">C / C++ / Python</span>
            <span class="tag">Embedded Linux / Yocto / BSP</span>
            <span class="tag">Firmware</span>
            <span class="tag">IoT SDK</span>
            <span class="tag">GitHub / Jira / SVN</span>
            <span class="tag">CI/CD</span>
            <span class="tag">Wi-Fi / BLE / LoRa / 4G / 5G</span>
            <span class="tag">Cybersecurity</span>
            <span class="tag">SNMP / VLAN / L2-L3 Networking</span>
          </div>
        </section>
      </main>

      <footer>Built from the attached resume content.</footer>
    </div>
  </div>
</body>
</html>'''
css = ''':root{--bg:#0b1220;--card:#111a2e;--text:#e8eefc;--muted:#afbdd8;--accent:#7cc4ff;--line:#22304d}
*{box-sizing:border-box} body{margin:0;font-family:Inter,Arial,sans-serif;background:linear-gradient(180deg,#09101d 0%,#0b1220 100%);color:var(--text);line-height:1.55}
.wrap{max-width:980px;margin:0 auto;padding:32px 20px 56px}.card{background:rgba(17,26,46,.88);border:1px solid var(--line);border-radius:18px;box-shadow:0 20px 60px rgba(0,0,0,.28);overflow:hidden}
header{padding:34px 34px 24px;border-bottom:1px solid var(--line);background:linear-gradient(135deg,rgba(124,196,255,.12),rgba(124,196,255,0))}
.toprow{display:flex;justify-content:space-between;gap:16px;align-items:flex-start;flex-wrap:wrap} h1{margin:0;font-size:clamp(2rem,4vw,3.1rem);letter-spacing:-.03em}.subtitle{margin:8px 0 0;color:var(--accent);font-size:1.05rem;font-weight:600}
.contact{display:flex;flex-wrap:wrap;gap:10px 18px;margin-top:16px;color:var(--muted);font-size:.98rem}.pill,.btn{display:inline-flex;align-items:center;gap:8px;padding:8px 12px;border:1px solid var(--line);border-radius:999px;background:rgba(255,255,255,.03)}
.btn{color:#dff1ff;text-decoration:none;background:rgba(124,196,255,.12);border-color:rgba(124,196,255,.22);font-weight:700}.btn:hover{filter:brightness(1.05)} main{padding:8px 34px 34px} section{padding:24px 0;border-bottom:1px solid var(--line)} section:last-child{border-bottom:0}
h2{margin:0 0 14px;font-size:1.2rem;text-transform:uppercase;letter-spacing:.12em;color:#cfe2ff} p{margin:0 0 12px}.job{margin-bottom:22px}.job:last-child{margin-bottom:0}.jobhead{display:flex;flex-wrap:wrap;justify-content:space-between;gap:6px;align-items:baseline;margin-bottom:4px}.role{font-weight:700;font-size:1.02rem}.org{color:var(--accent);font-weight:600}.meta{color:var(--muted);font-size:.95rem} ul{margin:10px 0 0 20px;padding:0} li{margin:7px 0}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:14px}.box{padding:16px;border:1px solid var(--line);border-radius:14px;background:rgba(255,255,255,.03)}.skills{display:flex;flex-wrap:wrap;gap:10px}.tag{padding:8px 11px;border-radius:999px;background:rgba(124,196,255,.12);border:1px solid rgba(124,196,255,.22);color:#dff1ff;font-size:.94rem}
footer{padding:18px 34px 28px;color:var(--muted);font-size:.92rem}@media (max-width:640px){header,main,footer{padding-left:18px;padding-right:18px}.jobhead,.toprow{flex-direction:column;align-items:flex-start}}'''
readme = '''# Resume Site\n\n## Local preview\npython3 -m http.server 8000\n\nOpen http://localhost:8000\n\n## PDF button\nPlace a file named `Annapurna_Resume_Concise.pdf` in this folder.\nThe download button already points to that filename.\n\n## GitHub Pages\n1. Put `index.html`, `styles.css`, and the PDF in the repo root.\n2. Enable GitHub Pages from the repository settings.\n3. Choose the root branch/folder.\n4. Visit the generated Pages URL.\n'''
(out/'index.html').write_text(html, encoding='utf-8')
(out/'styles.css').write_text(css, encoding='utf-8')
(out/'README.md').write_text(readme, encoding='utf-8')
print('created', [p.name for p in out.iterdir() if p.name in ['index.html','styles.css','README.md']])