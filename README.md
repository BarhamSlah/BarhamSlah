<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Barham Salahaddin — Portfolio</title>
  <style>
    :root {
      --bg-page: #070b14;
      --bg-card: #0c1220;
      --bg-card-alt: #10182b;
      --border: #1b2842;
      --text-main: #eef3fb;
      --text-muted: #93a4bd;
      --gold: #f5b942;
      --blue: #38bdf8;
      --green: #22c55e;
    }

    * {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }

    body {
      font-family: system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
      background: var(--bg-page);
      color: var(--text-main);
      padding: 24px 16px 48px;
      line-height: 1.5;
    }

    .portfolio-shell {
      max-width: 1120px;
      margin: 0 auto;
      background: #090e1a;
      border: 1px solid var(--border);
      border-radius: 16px;
      padding: 20px;
      box-shadow: 0 24px 60px rgba(0, 0, 0, 0.55);
    }

    /* Top Hero Banner */
    .hero-banner {
      position: relative;
      border-radius: 14px;
      overflow: hidden;
      border: 1px solid var(--border);
      min-height: 230px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 20px;
      padding: 24px 28px;
      background:
        linear-gradient(90deg, rgba(7, 11, 20, 0.88) 0%, rgba(7, 11, 20, 0.58) 55%, rgba(7, 11, 20, 0.78) 100%),
        url("assets/moonlit-banner.jpg") center/cover no-repeat,
        radial-gradient(circle at 65% 22%, rgba(250, 204, 21, 0.22), transparent 35%),
        linear-gradient(180deg, #0b1326 0%, #10203d 65%, #16283c 100%);
    }

    .hero-left {
      display: flex;
      align-items: center;
      gap: 20px;
      z-index: 1;
    }

    .avatar-ring {
      width: 96px;
      height: 96px;
      border-radius: 50%;
      border: 2px solid var(--gold);
      background: rgba(9, 14, 26, 0.88);
      display: grid;
      place-items: center;
      font-size: 1.65rem;
      font-weight: 700;
      color: var(--gold);
      flex-shrink: 0;
    }

    .hero-title {
      font-size: 1.9rem;
      font-weight: 700;
      display: flex;
      align-items: center;
      gap: 8px;
    }

    .hero-sub {
      font-size: 1rem;
      color: #dbeafe;
      margin-top: 2px;
    }

    .hero-meta {
      font-size: 0.86rem;
      color: var(--text-muted);
      margin-top: 6px;
    }

    .hero-tagline {
      font-size: 0.88rem;
      color: #cbd5e1;
      margin-top: 8px;
    }

    .hero-right {
      display: flex;
      flex-direction: column;
      align-items: flex-end;
      justify-content: space-between;
      align-self: stretch;
      z-index: 1;
      gap: 16px;
    }

    .banner-quote {
      font-style: italic;
      color: #f8fafc;
      font-size: 0.95rem;
      text-align: right;
    }

    .pill-row {
      display: flex;
      flex-wrap: wrap;
      gap: 8px;
      justify-content: flex-end;
    }

    .pill {
      background: rgba(12, 18, 32, 0.88);
      border: 1px solid #283858;
      color: var(--text-main);
      padding: 5px 12px;
      border-radius: 999px;
      font-size: 0.78rem;
      font-weight: 600;
    }

    /* Main Grid */
    .main-grid {
      display: grid;
      grid-template-columns: 280px 1fr;
      gap: 16px;
      margin-top: 16px;
    }

    .card {
      background: var(--bg-card);
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 16px;
    }

    .section-heading {
      font-size: 0.98rem;
      font-weight: 700;
      margin-bottom: 12px;
      display: flex;
      align-items: center;
      gap: 8px;
    }

    .section-heading .star,
    .section-heading .folder {
      color: var(--gold);
    }

    /* About Me Column */
    .about-copy {
      font-size: 0.84rem;
      color: #cbd5e1;
      margin-bottom: 14px;
    }

    .about-list {
      list-style: none;
      font-size: 0.83rem;
      color: var(--text-muted);
      display: grid;
      gap: 7px;
      margin-bottom: 18px;
    }

    .about-footer {
      text-align: center;
      font-size: 0.85rem;
      font-weight: 600;
      color: #e2e8f0;
      padding-top: 8px;
      border-top: 1px solid rgba(255, 255, 255, 0.06);
    }

    /* Right Column Stack */
    .right-col {
      display: grid;
      gap: 16px;
    }

    /* Technical Arsenal */
    .arsenal-grid {
      display: grid;
      grid-template-columns: repeat(8, 1fr);
      gap: 10px;
    }

    .tool-tile {
      background: var(--bg-card-alt);
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 12px 6px;
      text-align: center;
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 6px;
    }

    .tool-badge {
      width: 34px;
      height: 34px;
      border-radius: 8px;
      display: grid;
      place-items: center;
      font-weight: 700;
      font-size: 0.82rem;
      background: rgba(56, 189, 248, 0.14);
      color: var(--blue);
    }

    .tool-label {
      font-size: 0.74rem;
      color: #cbd5e1;
    }

    /* Featured Projects */
    .projects-grid {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 12px;
    }

    .project-card {
      background: var(--bg-card-alt);
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 14px;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      gap: 10px;
    }

    .project-title {
      font-size: 0.9rem;
      font-weight: 700;
      color: var(--text-main);
    }

    .project-stack {
      font-size: 0.74rem;
      color: var(--text-muted);
      margin-top: 2px;
    }

    .project-desc {
      font-size: 0.8rem;
      color: #cbd5e1;
      margin-top: 6px;
    }

    .project-link {
      font-size: 0.78rem;
      color: var(--blue);
      text-decoration: none;
      font-weight: 600;
    }

    /* Bottom Row */
    .bottom-grid {
      display: grid;
      grid-template-columns: 1.35fr 0.75fr 1fr 1fr;
      gap: 12px;
      margin-top: 16px;
    }

    .heatmap-sub {
      font-size: 0.78rem;
      color: var(--text-muted);
      margin-bottom: 10px;
    }

    .heatmap-grid {
      display: grid;
      grid-template-columns: repeat(22, 1fr);
      gap: 3px;
    }

    .hm-cell {
      aspect-ratio: 1;
      border-radius: 2px;
      background: #162238;
    }

    .hm-1 { background: #14532d; }
    .hm-2 { background: #15803d; }
    .hm-3 { background: #22c55e; }
    .hm-4 { background: #4ade80; }

    .stat-rows {
      display: grid;
      gap: 10px;
      font-size: 0.82rem;
    }

    .stat-row {
      display: flex;
      justify-content: space-between;
      align-items: center;
    }

    .stat-val {
      font-weight: 700;
      color: var(--gold);
    }

    .lang-box {
      display: flex;
      align-items: center;
      gap: 12px;
    }

    .donut {
      width: 66px;
      height: 66px;
      border-radius: 50%;
      background: conic-gradient(
        #f59e0b 0% 58.5%,
        #38bdf8 58.5% 82.6%,
        #818cf8 82.6% 100%
      );
      position: relative;
      flex-shrink: 0;
    }

    .donut::after {
      content: "";
      position: absolute;
      inset: 14px;
      border-radius: 50%;
      background: var(--bg-card);
    }

    .lang-legend {
      font-size: 0.76rem;
      display: grid;
      gap: 4px;
      width: 100%;
    }

    .lang-item {
      display: flex;
      justify-content: space-between;
      gap: 8px;
    }

    .quote-panel {
      display: flex;
      flex-direction: column;
      justify-content: center;
      min-height: 118px;
      background:
        linear-gradient(135deg, rgba(9, 14, 26, 0.85), rgba(20, 33, 61, 0.75)),
        radial-gradient(circle at 75% 30%, rgba(56, 189, 248, 0.16), transparent 55%);
    }

    .quote-text {
      font-style: italic;
      font-size: 0.9rem;
      color: #f8fafc;
    }

    @media (max-width: 960px) {
      .main-grid,
      .bottom-grid,
      .projects-grid {
        grid-template-columns: 1fr;
      }

      .arsenal-grid {
        grid-template-columns: repeat(4, 1fr);
      }

      .hero-banner {
        flex-direction: column;
        align-items: flex-start;
      }

      .hero-right {
        align-items: flex-start;
      }
    }
  </style>
</head>
<body>
  <div class="portfolio-shell">
    <!-- Top Banner -->
    <header class="hero-banner">
      <div class="hero-left">
        <div class="avatar-ring">&lt;/&gt;</div>
        <div>
          <h1 class="hero-title">Barham Salahaddin <span>&#10227;</span></h1>
          <div class="hero-sub">| Java Backend Developer in Progress</div>
          <div class="hero-meta">Software Engineering Student | Kurdistan - Iraq &#9906;</div>
          <p class="hero-tagline">
            Passionate about building reliable and scalable software.<br />
            Currently on a journey to become a professional Java Backend Developer.
          </p>
        </div>
      </div>

      <div class="hero-right">
        <div class="banner-quote">"Dream Big,<br />Code Better."</div>
        <div class="pill-row">
          <span class="pill">Java</span>
          <span class="pill">PostgreSQL</span>
          <span class="pill">Git</span>
          <span class="pill">GitHub</span>
        </div>
      </div>
    </header>

    <!-- Middle Two-Column Section -->
    <div class="main-grid">
      <aside class="card">
        <h2 class="section-heading"><span class="star">&#9733;</span> About Me</h2>
        <p class="about-copy">
          I'm Barham Salahaddin, an Software Engineering student and a Java enthusiast. I love learning new technologies, solving problems, and building useful projects. My goal is to become a skilled Java Backend Developer and contribute to amazing projects.
        </p>
        <ul class="about-list">
          <li>&#9906; Kurdistan - Iraq</li>
          <li>&#127891; Software Engineering Student</li>
          <li>&lt;/&gt; Java Developer (in progress)</li>
          <li>&#9993; barham@example.com</li>
        </ul>
        <div class="about-footer">Learn &bull; Build &bull; Improve</div>
      </aside>

      <div class="right-col">
        <section class="card">
          <h2 class="section-heading">&#128295; Technical Arsenal</h2>
          <div class="arsenal-grid">
            <div class="tool-tile"><div class="tool-badge">Java</div><span class="tool-label">Java</span></div>
            <div class="tool-tile"><div class="tool-badge">PG</div><span class="tool-label">PostgreSQL</span></div>
            <div class="tool-tile"><div class="tool-badge">Git</div><span class="tool-label">Git</span></div>
            <div class="tool-tile"><div class="tool-badge">GH</div><span class="tool-label">GitHub</span></div>
            <div class="tool-tile"><div class="tool-badge">IJ</div><span class="tool-label">IntelliJ IDEA</span></div>
            <div class="tool-tile"><div class="tool-badge">VS</div><span class="tool-label">VS Code</span></div>
            <div class="tool-tile"><div class="tool-badge">SQL</div><span class="tool-label">SQL</span></div>
            <div class="tool-tile"><div class="tool-badge">LNX</div><span class="tool-label">Linux</span></div>
          </div>
        </section>

        <section class="card">
          <h2 class="section-heading"><span class="folder">&#128193;</span> Featured Projects</h2>
          <div class="projects-grid">
            <article class="project-card">
              <div>
                <h3 class="project-title">System_Bank_Account</h3>
                <div class="project-stack">Java &bull; OOP &bull; Collections</div>
                <p class="project-desc">A console banking system built with Java.</p>
              </div>
              <a class="project-link" href="https://github.com/BarhamSlah?tab=repositories" target="_blank" rel="noopener noreferrer">&rarr; View Repository</a>
            </article>

            <article class="project-card">
              <div>
                <h3 class="project-title">PostgreSQL Learning</h3>
                <div class="project-stack">SQL &bull; Database</div>
                <p class="project-desc">My notes and examples for PostgreSQL.</p>
              </div>
              <a class="project-link" href="https://github.com/BarhamSlah/PostgreSQL" target="_blank" rel="noopener noreferrer">&rarr; View Repository</a>
            </article>

            <article class="project-card">
              <div>
                <h3 class="project-title">Software Engineering</h3>
                <div class="project-stack">SE Concepts &bull; Projects</div>
                <p class="project-desc">Study notes and resources for Software Engineering.</p>
              </div>
              <a class="project-link" href="https://github.com/BarhamSlah?tab=repositories" target="_blank" rel="noopener noreferrer">&rarr; View Repository</a>
            </article>
          </div>
        </section>
      </div>
    </div>

    <!-- Bottom Stats Row -->
    <section class="bottom-grid">
      <div class="card">
        <h2 class="section-heading">&#128202; GitHub Stats</h2>
        <div class="heatmap-sub">1,095 Contributions in the Last Year</div>
        <div class="heatmap-grid" id="heatmap"></div>
      </div>

      <div class="card">
        <div class="stat-rows">
          <div class="stat-row"><span>Repositories</span><span class="stat-val">21</span></div>
          <div class="stat-row"><span>Followers</span><span class="stat-val">12</span></div>
          <div class="stat-row"><span>Following</span><span class="stat-val">8</span></div>
        </div>
      </div>

      <div class="card">
        <h2 class="section-heading">&#127919; Languages</h2>
        <div class="lang-box">
          <div class="donut" aria-hidden="true"></div>
          <div class="lang-legend">
            <div class="lang-item"><span>Java</span><strong>58.5%</strong></div>
            <div class="lang-item"><span>SQL</span><strong>24.1%</strong></div>
            <div class="lang-item"><span>Other</span><strong>17.4%</strong></div>
          </div>
        </div>
      </div>

      <div class="card quote-panel">
        <p class="quote-text">"Keep going...<br />You're closer<br />than you think."</p>
      </div>
    </section>
  </div>

  <script>
    const heatmap = document.getElementById("heatmap");
    const levels = ["", "hm-1", "hm-2", "hm-3", "hm-4"];
    for (let i = 0; i < 154; i++) {
      const cell = document.createElement("div");
      const level = levels[(i * 7 + (i % 5)) % levels.length];
      cell.className = level ? `hm-cell ${level}` : "hm-cell";
      heatmap.appendChild(cell);
    }
  </script>
</body>
</html>
