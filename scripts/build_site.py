import json
import os

with open('i18n/translations.json', 'r', encoding='utf-8') as f:
    TRANSLATIONS = json.load(f)

with open('data/repositories.json', 'r', encoding='utf-8') as f:
    REPOSITORIES = json.load(f)

SCHEMA_GRAPH = {
    "@context": "https://schema.org",
    "@graph": [
        {
            "@type": "Person",
            "@id": "https://lagosproject.github.io/#person",
            "name": "Pablo Fernández Lagos",
            "alternateName": "lagosproject",
            "url": "https://lagosproject.github.io/",
            "jobTitle": "Computer Engineer · M.Sc. AI · M.Sc. Bioinformatics",
            "alumniOf": "Universidad Politécnica de Madrid (UPM)",
            "knowsAbout": [
                "Clinical Bioinformatics",
                "Sanger Sequencing",
                "Artificial Intelligence",
                "Deep Learning",
                "Perceptual Video Coding",
                "Android Development",
                "Kotlin",
                "Tauri"
            ],
            "sameAs": [
                "https://github.com/lagosproject",
                "https://orcid.org/0009-0006-1833-1387",
                "https://www.linkedin.com/in/pabloferlagos",
                "https://huggingface.co/lagosproject",
                "https://www.kaggle.com/g5fighter",
                "https://lagosproject.itch.io/",
                "https://sketchfab.com/lagosproject"
            ]
        },
        {
            "@type": "WebSite",
            "@id": "https://lagosproject.github.io/#website",
            "url": "https://lagosproject.github.io/",
            "name": "Pablo Fernández Lagos (LagosProject) Digital Laboratory",
            "publisher": {
                "@id": "https://lagosproject.github.io/#person"
            }
        },
        {
            "@type": "SoftwareApplication",
            "name": "PS Analyzer",
            "applicationCategory": "HealthApplication, DeveloperApplication",
            "operatingSystem": "Windows, macOS, Linux",
            "description": "Comprehensive local-first Sanger sequencing chromatogram analysis and clinical reporting tool.",
            "codeRepository": "https://github.com/lagosproject/ps-analyzer",
            "author": { "@id": "https://lagosproject.github.io/#person" }
        },
        {
            "@type": "SoftwareApplication",
            "name": "PAVEN",
            "applicationCategory": "MultimediaApplication, ResearchApplication",
            "operatingSystem": "Cross-platform (Python / PyTorch)",
            "description": "Perceptual Algorithm for Versatile video Encoding using Neural networks (Elsevier EAAI 2025).",
            "codeRepository": "https://github.com/lagosproject/paven",
            "downloadUrl": "https://huggingface.co/lagosproject/paven",
            "author": { "@id": "https://lagosproject.github.io/#person" }
        },
        {
            "@type": "SoftwareApplication",
            "name": "StockTaggerIA",
            "applicationCategory": "MultimediaApplication, DeveloperApplication",
            "operatingSystem": "Cross-platform (Go)",
            "description": "AI-powered stock photography SEO metadata and auto-tagging tool via Google Gemini Vision AI.",
            "codeRepository": "https://github.com/lagosproject/StockTaggerIA",
            "author": { "@id": "https://lagosproject.github.io/#person" }
        },
        {
            "@type": "SoftwareApplication",
            "name": "Koya Launcher",
            "applicationCategory": "PersonalizationApplication",
            "operatingSystem": "Android",
            "description": "Minimalist Android home launcher designed to reduce digital distractions.",
            "codeRepository": "https://github.com/lagosproject/koya-launcher",
            "installUrl": "https://play.google.com/store/apps/details?id=com.lagosproject.koya",
            "author": { "@id": "https://lagosproject.github.io/#person" }
        },
        {
            "@type": "SoftwareApplication",
            "name": "NodeBoard",
            "applicationCategory": "GameApplication",
            "operatingSystem": "Web",
            "description": "High-velocity, local-first narrative and tactical command console for tabletop RPG Game Masters.",
            "codeRepository": "https://github.com/lagosproject/nodeboard",
            "author": { "@id": "https://lagosproject.github.io/#person" }
        }
    ]
}

def render_page(lang):
    t = TRANSLATIONS[lang]
    chordslots = next(repo for repo in REPOSITORIES if repo["id"] == "chordslots")
    is_root = (lang == 'en')
    base_prefix = "" if is_root else "../"
    canonical_url = "https://lagosproject.github.io/" if is_root else f"https://lagosproject.github.io/{lang}/"
    
    en_link = "./" if is_root else "../"
    es_link = "./es/" if is_root else ("./" if lang == "es" else "../es/")
    fr_link = "./fr/" if is_root else ("./" if lang == "fr" else "../fr/")

    typewriter_json = json.dumps(t["hero_typewriter"])
    schema_json = json.dumps(SCHEMA_GRAPH, indent=2)

    html = f"""<!DOCTYPE html>
<html lang="{t['html_lang']}">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>{t['meta_title']}</title>
    <meta name="description" content="{t['meta_desc']}"/>
    <meta name="keywords" content="{t['meta_keywords']}"/>
    <meta name="author" content="Pablo Fernández Lagos"/>
    <meta name="google-site-verification" content="google34f995c5b6e35f88" />
    
    <!-- Canonical & Alternate Multilingual Links -->
    <link rel="canonical" href="{canonical_url}" />
    <link rel="alternate" hreflang="x-default" href="https://lagosproject.github.io/" />
    <link rel="alternate" hreflang="en" href="https://lagosproject.github.io/" />
    <link rel="alternate" hreflang="es" href="https://lagosproject.github.io/es/" />
    <link rel="alternate" hreflang="fr" href="https://lagosproject.github.io/fr/" />

    <!-- Open Graph / Social Sharing -->
    <meta property="og:type" content="website" />
    <meta property="og:url" content="{canonical_url}" />
    <meta property="og:title" content="{t['meta_title']}" />
    <meta property="og:description" content="{t['meta_desc']}" />
    <meta property="og:image" content="https://lagosproject.github.io/img/lagos-project-social.png" />
    <meta property="og:image:width" content="1920" />
    <meta property="og:image:height" content="1080" />
    <meta property="og:image:alt" content="Lagos Project" />
    
    <!-- Twitter / X Cards -->
    <meta name="twitter:card" content="summary_large_image" />
    <meta name="twitter:url" content="{canonical_url}" />
    <meta name="twitter:title" content="{t['meta_title']}" />
    <meta name="twitter:description" content="{t['meta_desc']}" />
    <meta name="twitter:image" content="https://lagosproject.github.io/img/lagos-project-social.png" />

    <link rel="icon" href="{base_prefix}favicon.ico" sizes="16x16 32x32 48x48" />
    <link rel="icon" type="image/svg+xml" sizes="any" href="{base_prefix}img/lagos-project-simbolo-monocolor-invertido.svg" media="(prefers-color-scheme: light)" />
    <link rel="icon" type="image/svg+xml" sizes="any" href="{base_prefix}img/lagos-project-simbolo-monocolor.svg" media="(prefers-color-scheme: dark)" />
    <link rel="apple-touch-icon" href="{base_prefix}img/lagos-project-perfil.png" />
    <link rel="preconnect" href="https://fonts.googleapis.com" />
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
    <link rel="preload" href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Montserrat:wght@500;700;800&family=Fira+Code:wght@400;500&display=swap" as="style" onload="this.onload=null;this.rel='stylesheet'" />
    <noscript><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Montserrat:wght@500;700;800&family=Fira+Code:wght@400;500&display=swap" /></noscript>
    <link rel="stylesheet" type="text/css" href="{base_prefix}index.css" />
    
    <!-- Structured Data (JSON-LD) -->
    <script type="application/ld+json">
{schema_json}
    </script>

    <script src="{base_prefix}background.js" defer></script>
    <script src="{base_prefix}data/repositories.js" defer></script>
    <script src="{base_prefix}matrix.js" defer></script>
  </head>
  <body>
    <!-- Header / Navigation -->
    <header class="header home-header">
      <div class="container header-container">
        <a href="#" class="logo" id="nav-logo">
          <img class="logo-img" src="{base_prefix}img/lagos-project-simbolo.svg" alt="" width="32" height="40" decoding="async" />
          <span class="logo-text">Lagos Project</span>
        </a>
        <nav class="nav-links">
          <a href="#pillar-a" class="nav-link" id="nav-bio">
            <span>{t['nav_bio']}</span>
          </a>
          <a href="#pillar-b" class="nav-link" id="nav-ai">
            <span>{t['nav_ai']}</span>
          </a>
          <a href="#studio-section" class="nav-link" id="nav-studio">
            <span>{t['nav_studio']}</span>
          </a>
          <a href="#matrix-section" class="nav-link" id="nav-repos">
            <span>{t['nav_repos']}</span>
          </a>
          <a href="{base_prefix}profiles/" class="nav-link" id="nav-profiles">
            <svg viewBox="0 0 24 24">
              <path d="M3.9 12c0-1.71 1.39-3.1 3.1-3.1h4V7H7c-2.76 0-5 2.24-5 5s2.24 5 5 5h4v-1.9H7c-1.71 0-3.1-1.39-3.1-3.1zM8 13h8v-2H8v2zm9-6h-4v1.9h4c1.71 0 3.1 1.39 3.1 3.1s-1.39 3.1-3.1 3.1h-4V17h4c2.76 0 5-2.24 5-5s-2.24-5-5-5z"/>
            </svg>
            <span>{t['nav_profiles']}</span>
          </a>

          <!-- Minimal Language Dropdown -->
          <div class="lang-dropdown" id="lang-dropdown">
            <button class="lang-dropdown-btn" type="button" aria-haspopup="true" aria-expanded="false" aria-label="Language: {lang.upper()}">
              <span class="globe-icon">🌐</span>
              <span class="current-lang-code">{lang.upper()}</span>
              <span class="lang-chevron">▾</span>
            </button>
            <div class="lang-dropdown-menu" role="menu">
              <a href="{en_link}" class="lang-dropdown-item {'active' if lang == 'en' else ''}" hreflang="en" role="menuitem">
                <span>English</span>
                <span class="lang-badge">EN</span>
              </a>
              <a href="{es_link}" class="lang-dropdown-item {'active' if lang == 'es' else ''}" hreflang="es" role="menuitem">
                <span>Español</span>
                <span class="lang-badge">ES</span>
              </a>
              <a href="{fr_link}" class="lang-dropdown-item {'active' if lang == 'fr' else ''}" hreflang="fr" role="menuitem">
                <span>Français</span>
                <span class="lang-badge">FR</span>
              </a>
            </div>
          </div>
        </nav>
      </div>
    </header>

    <!-- Main Container -->
    <main class="container">
      
      <!-- Hero Section -->
      <section class="hero" id="hero-section" style="text-align: center;">
        <div class="hero-title-container" style="height: auto; margin-bottom: 0.5rem;">
          <h1 class="hero-title-3d" style="letter-spacing: -1.5px; margin: 0;">{t['hero_name']}</h1>
        </div>
        <div style="margin-bottom: 2rem;">
          <span style="display: inline-block; font-family: var(--font-mono); font-size: 0.95rem; color: var(--accent-blue); background: rgba(0, 163, 255, 0.08); border: 1px solid rgba(0, 163, 255, 0.25); padding: 6px 18px; border-radius: 20px; letter-spacing: 0.5px;">
            {t['hero_subtitle']}
          </span>
        </div>
        
        <div class="terminal-window">
          <div class="terminal-header">
            <div class="terminal-dots">
              <div class="terminal-dot red"></div>
              <div class="terminal-dot yellow"></div>
              <div class="terminal-dot green"></div>
            </div>
            <div class="terminal-title">status.sh</div>
            <div style="width: 52px;"></div>
          </div>
          <div class="terminal-body">
            <span class="terminal-prompt">lagosproject@research:~$</span>
            <span id="typewriter"></span>
          </div>
        </div>
      </section>

      <!-- ====================================================================
           TIER 1: CLINICAL BIOINFORMATICS & HIGH-PERFORMANCE GENOMICS
           ==================================================================== -->
      <section class="section" id="pillar-a">
        <div class="section-grid">
          <div class="section-info">
            <h2 class="section-title">{t['bio_heading']}</h2>
            <p class="section-text">{t['bio_intro']}</p>
            <p class="section-text" style="font-size: 0.95rem; border-left: 2px solid var(--accent-blue); padding-left: 1rem; color: var(--text-secondary);">
              {t['bio_detail']}
            </p>
            <div class="stack-badges" style="margin-bottom: 1.5rem;">
              <span class="stack-badge">Angular</span>
              <span class="stack-badge">Tauri</span>
              <span class="stack-badge">Python</span>
              <span class="stack-badge">Rust</span>
              <span class="stack-badge">Tracy</span>
              <span class="stack-badge">VEP</span>
            </div>
            <div style="display: flex; flex-wrap: wrap; gap: 1rem;">
              <a href="https://github.com/lagosproject/ps-analyzer" target="_blank" rel="noopener noreferrer" class="btn btn-blue" style="padding: 10px 18px; font-size: 0.9rem;">
                <svg viewBox="0 0 24 24" style="width: 18px; height: 18px; fill: currentColor;"><path d="M12 0C5.37 0 0 5.37 0 12c0 5.31 3.435 9.795 8.205 11.385.6.105.825-.255.825-.57 0-.285-.015-1.23-.015-2.235-3.015.555-3.795-.735-4.035-1.41-.135-.345-.72-1.41-1.23-1.695-.42-.225-1.02-.78-.015-.795.945-.015 1.62.87 1.845 1.23 1.08 1.815 2.805 1.305 3.495.99.105-.78.42-1.305.765-1.605-2.67-.3-5.46-1.335-5.46-5.925 0-1.305.465-2.385 1.23-3.225-.12-.3-.54-1.53.12-3.18 0 0 1.005-.315 3.3 1.23.96-.27 1.98-.405 3-.405s2.04.135 3 .405c2.295-1.56 3.3-1.23 3.3-1.23.66 1.65.24 2.88.12 3.18.765.84 1.23 1.905 1.23 3.225 0 4.605-2.805 5.625-5.475 5.925.435.375.81 1.095.81 2.22 0 1.605-.015 2.895-.015 3.3 0 .315.225.69.825.57A12.02 12.02 0 0024 12c0-6.63-5.37-12-12-12z"/></svg>
                <span>{t['bio_btn_ps']}</span>
              </a>
              <a href="https://github.com/lagosproject/bio-engine" target="_blank" rel="noopener noreferrer" class="btn btn-green" style="padding: 10px 18px; font-size: 0.9rem;">
                <svg viewBox="0 0 24 24" style="width: 18px; height: 18px; fill: currentColor;"><path d="M12 0C5.37 0 0 5.37 0 12c0 5.31 3.435 9.795 8.205 11.385.6.105.825-.255.825-.57 0-.285-.015-1.23-.015-2.235-3.015.555-3.795-.735-4.035-1.41-.135-.345-.72-1.41-1.23-1.695-.42-.225-1.02-.78-.015-.795.945-.015 1.62.87 1.845 1.23 1.08 1.815 2.805 1.305 3.495.99.105-.78.42-1.305.765-1.605-2.67-.3-5.46-1.335-5.46-5.925 0-1.305.465-2.385 1.23-3.225-.12-.3-.54-1.53.12-3.18 0 0 1.005-.315 3.3 1.23.96-.27 1.98-.405 3-.405s2.04.135 3 .405c2.295-1.56 3.3-1.23 3.3-1.23.66 1.65.24 2.88.12 3.18.765.84 1.23 1.905 1.23 3.225 0 4.605-2.805 5.625-5.475 5.925.435.375.81 1.095.81 2.22 0 1.605-.015 2.895-.015 3.3 0 .315.225.69.825.57A12.02 12.02 0 0024 12c0-6.63-5.37-12-12-12z"/></svg>
                <span>{t['bio_btn_engine']}</span>
              </a>
            </div>
          </div>
          <div class="card-wrapper">
            <!-- Sanger Chromatogram Variant Viewer -->
            <div class="sanger-card">
              <div class="sanger-header">
                <div class="sanger-controls">
                  <div class="sanger-control red"></div>
                  <div class="sanger-control yellow"></div>
                  <div class="sanger-control green"></div>
                </div>
                <div class="sanger-title">sanger_trace.ab1</div>
                <div class="sanger-status-dot pulse-green"></div>
              </div>
              <div class="sanger-body">
                <canvas id="sanger-canvas"></canvas>
                <div class="sanger-sequence-row" id="sanger-sequence"></div>
              </div>
              <div class="sanger-footer">
                <div class="sanger-variant-badge" id="sanger-variant-badge">
                  <span id="variant-glow-dot" class="pulse-blue-glow"></span>
                  <span id="variant-label">c.682G (Wildtype)</span>
                </div>
              </div>
            </div>
          </div>
        </div>

        <!-- DNA Embeddings UMAP Card -->
        <div style="margin-top: 4rem; display: grid; grid-template-columns: 1fr 1.2fr; gap: 4rem; align-items: center;">
          <div class="card-wrapper">
            <div class="glass-card" style="padding: 20px; background: linear-gradient(135deg, rgba(99, 102, 241, 0.05), rgba(8, 9, 12, 0.95)); border-color: rgba(99, 102, 241, 0.25); text-align: center;">
              <div style="font-family: var(--font-heading); color: var(--accent-blue); font-size: 1.6rem; text-shadow: 0 0 20px rgba(0, 163, 255, 0.2); font-weight: 800; margin-bottom: 1rem;">
                UMAP EXPLORER
              </div>
              <div style="position: relative; width: 100%; max-width: 380px; margin: 0 auto 1.2rem auto; border-radius: 12px; overflow: hidden; background: rgba(0, 0, 0, 0.2); border: 1px solid rgba(255, 255, 255, 0.05); padding: 8px;">
                <picture>
                  <source srcset="{base_prefix}img/umap-dots.webp" type="image/webp" />
                  <img src="{base_prefix}img/umap-dots.png" alt="UMAP Latent Space Clusters Preview" width="596" height="411" loading="lazy" decoding="async" style="width: 100%; height: auto; aspect-ratio: 596 / 411; border-radius: 8px; display: block; filter: saturate(1.15) brightness(1.05);" />
                </picture>
              </div>
              <div style="font-family: var(--font-mono); font-size: 0.8rem; color: var(--text-muted); max-width: 320px; margin: 0 auto;">
                {t['umap_badge_info']}
              </div>
            </div>
          </div>
          <div class="section-info">
            <h3 class="section-subtitle">{t['umap_title']}</h3>
            <p class="section-text">{t['umap_desc']}</p>
            <div style="display: flex; gap: 1rem; flex-wrap: wrap;">
              <a href="https://lagosproject.github.io/DNAEmbeddings/" target="_blank" rel="noopener noreferrer" class="btn btn-blue" id="launch-umap-btn">
                <svg viewBox="0 0 24 24"><path d="M19 19H5V5h7V3H5c-1.11 0-2 .9-2 2v14c0 1.1.89 2 2 2h14c1.1 0 2-.9 2-2v-7h-2v7zM14 3v2h3.59l-9.83 9.83 1.41 1.41L19 6.41V10h2V3h-7z"/></svg>
                <span>{t['btn_launch_demo']}</span>
              </a>
              <a href="https://github.com/lagosproject/DNAEmbeddings" target="_blank" rel="noopener noreferrer" class="btn" style="background: rgba(255, 255, 255, 0.05); border: 1px solid var(--border-card); color: var(--text-primary);">
                <span>GitHub Repo</span>
              </a>
            </div>
          </div>
        </div>

        <!-- Academic Publications -->
        <div style="margin-top: 4rem; text-align: center;">
          <h3 class="section-subtitle" style="font-size: 1.5rem; margin-bottom: 0.5rem;">{t['academic_heading']}</h3>
          <p class="section-text" style="max-width: 600px; margin: 0 auto 1.5rem auto; font-size: 0.95rem;">
            {t['academic_sub']}
          </p>
          
          <div class="publications-grid">
            <!-- Paper 1: PAVEN -->
            <div class="publication-card">
              <div class="pub-badge">EAAI Journal (Elsevier 2025)</div>
              <h4 class="pub-title">PAVEN: A Perceptual Algorithm for Versatile Video Encoding using Neural Networks</h4>
              <p class="pub-authors">P. Fernández-Lagos, B. Ríos, H. Kalva, G. Cebrián-Márquez, G. Vigueras, A. J. Díaz-Honrubia</p>
              <div class="pub-meta" style="flex-wrap: wrap; gap: 0.75rem;">
                <a href="https://doi.org/10.1016/j.engappai.2025.111664" target="_blank" rel="noopener noreferrer" class="pub-link">
                  <span>DOI: 10.1016/j.engappai.2025.111664</span>
                </a>
                <a href="https://github.com/lagosproject/paven" target="_blank" rel="noopener noreferrer" class="pub-link" style="color: var(--accent-blue);">
                  <span>GitHub Source</span>
                </a>
                <a href="https://huggingface.co/lagosproject/paven" target="_blank" rel="noopener noreferrer" class="pub-link" style="color: #f59e0b; font-weight: 600;">
                  <span>🤗 Hugging Face Model</span>
                </a>
              </div>
            </div>

            <!-- Paper 2: ICME -->
            <div class="publication-card">
              <div class="pub-badge">IEEE ICME (Conference 2024)</div>
              <h4 class="pub-title">Saliency Dataset and Predictive Model for Areas of Interest in VVC Perceptual Coding</h4>
              <p class="pub-authors">J. Kessler-Martín, P. Fernández-Lagos, D. García-Lucas, G. Cebrián-Márquez, B. Ríos, G. Vigueras, A. J. Díaz-Honrubia</p>
              <div class="pub-meta">
                <a href="https://doi.org/10.1109/ICME57554.2024.10687868" target="_blank" rel="noopener noreferrer" class="pub-link">
                  <span>DOI: 10.1109/ICME57554.2024.10687868</span>
                </a>
              </div>
            </div>
          </div>
        </div>
      </section>

      <!-- ====================================================================
           TIER 1: APPLIED AI & MULTIMODAL COMPUTER VISION
           ==================================================================== -->
      <section class="section" id="pillar-b">
        <div style="text-align: center; max-width: 850px; margin: 0 auto 3.5rem auto;">
          <h2 class="section-title" style="font-size: 2.2rem; margin-bottom: 0.75rem;">{t['ai_heading']}</h2>
          <p class="section-text" style="font-size: 1.05rem;">{t['ai_intro']}</p>
        </div>

        <!-- Vision AI & Local Automation Utilities -->
        <div class="ai-tools-grid">
          <!-- StockTaggerIA -->
          <div class="glass-card ai-tool-card">
            <div>
              <div class="ai-tool-header">
                <span class="repo-category-tag ai-vision">Gemini Vision AI</span>
                <span class="ai-tool-lang">Go CLI</span>
              </div>
              <h3 class="ai-tool-title">{t['stocktagger_title']}</h3>
              <p class="ai-tool-desc">{t['stocktagger_desc']}</p>
            </div>
            <div class="ai-tool-footer">
              <div class="stack-badges" style="margin-bottom: 1rem;">
                <span class="stack-badge">Golang</span>
                <span class="stack-badge">Gemini 1.5</span>
                <span class="stack-badge">EXIF/IPTC</span>
              </div>
              <a href="https://github.com/lagosproject/StockTaggerIA" target="_blank" rel="noopener noreferrer" class="repo-action-btn primary">
                <span>GitHub Source</span>
              </a>
            </div>
          </div>

          <!-- ImageLabelIA -->
          <div class="glass-card ai-tool-card">
            <div>
              <div class="ai-tool-header">
                <span class="repo-category-tag ai-vision">Local Transformers</span>
                <span class="ai-tool-lang">Tauri / ONNX</span>
              </div>
              <h3 class="ai-tool-title">{t['imagelabel_title']}</h3>
              <p class="ai-tool-desc">{t['imagelabel_desc']}</p>
            </div>
            <div class="ai-tool-footer">
              <div class="stack-badges" style="margin-bottom: 1rem;">
                <span class="stack-badge">Python</span>
                <span class="stack-badge">ViT</span>
                <span class="stack-badge">DETR</span>
              </div>
              <a href="https://github.com/lagosproject/ImageLabelIA" target="_blank" rel="noopener noreferrer" class="repo-action-btn primary">
                <span>GitHub Source</span>
              </a>
            </div>
          </div>

          <!-- FaceFusion -->
          <div class="glass-card ai-tool-card">
            <div>
              <div class="ai-tool-header">
                <span class="repo-category-tag ai-vision">Deep Embeddings</span>
                <span class="ai-tool-lang">Docker / NAS</span>
              </div>
              <h3 class="ai-tool-title">{t['facefusion_title']}</h3>
              <p class="ai-tool-desc">{t['facefusion_desc']}</p>
            </div>
            <div class="ai-tool-footer">
              <div class="stack-badges" style="margin-bottom: 1rem;">
                <span class="stack-badge">InsightFace</span>
                <span class="stack-badge">PyTorch</span>
                <span class="stack-badge">Synology NAS</span>
              </div>
              <a href="https://github.com/lagosproject/FaceFusion" target="_blank" rel="noopener noreferrer" class="repo-action-btn primary">
                <span>GitHub Source</span>
              </a>
            </div>
          </div>
        </div>

        <!-- Audio Stacking Classifier Showcase -->
        <div class="audio-pipeline-showcase">
          <div class="card-wrapper" style="display: flex; justify-content: center;">
            <div class="ensemble-diagram">
              <div class="ensemble-header">
                <span class="ensemble-title">music_stacking_pipeline.py</span>
                <div class="editor-controls">
                  <div class="editor-control"></div>
                  <div class="editor-control"></div>
                </div>
              </div>
              <div class="ensemble-flow">
                <div class="ensemble-layer" data-step="0">
                  <div class="ensemble-node input">Audio Waveform (Mel-Spectrogram)</div>
                </div>
                <div class="ensemble-arrow">&darr;</div>
                <div class="ensemble-layer" data-step="1">
                  <div class="ensemble-node model">CLAP Embeddings (dense)</div>
                  <div class="ensemble-node model">BPM & MFCC Features</div>
                </div>
                <div class="ensemble-arrow">&darr;</div>
                <div class="ensemble-layer" data-step="2">
                  <div class="ensemble-node model" style="border-color: rgba(0, 163, 255, 0.25);">XGBoost</div>
                  <div class="ensemble-node model" style="border-color: rgba(0, 163, 255, 0.25);">LightGBM</div>
                  <div class="ensemble-node model" style="border-color: rgba(0, 163, 255, 0.25);">RandomForest</div>
                </div>
                <div class="ensemble-arrow">&darr;</div>
                <div class="ensemble-layer" data-step="3">
                  <div class="ensemble-node meta">Meta-Classifier Stacking Ensemble</div>
                </div>
                <div class="ensemble-arrow">&darr;</div>
                <div class="ensemble-layer" data-step="4">
                  <div class="ensemble-node input" style="border-color: var(--accent-green); color: #86efac; font-weight: 600;">Predicted Genre (e.g. Bachata, Reggaeton)</div>
                </div>
              </div>
            </div>
          </div>
          
          <div class="section-info">
            <div style="margin-bottom: 0.75rem;">
              <span class="repo-category-tag" style="background: rgba(16, 185, 129, 0.1); border: 1px solid rgba(16, 185, 129, 0.25); color: var(--accent-green);">
                Audio Machine Learning Pipeline
              </span>
            </div>
            <h3 class="section-subtitle" style="font-size: 1.8rem; margin-bottom: 1rem;">{t['music_title']}</h3>
            <p class="section-text" style="font-size: 1rem; line-height: 1.6; margin-bottom: 1rem;">{t['music_desc']}</p>
            <p class="section-text" style="font-size: 0.95rem; border-left: 2px solid var(--accent-green); padding-left: 1rem; color: var(--text-secondary); margin-bottom: 1.5rem;">
              {t['music_pipeline_detail']}
            </p>
            
            <div class="stack-badges">
              <span class="stack-badge">PyTorch</span>
              <span class="stack-badge">CLAP Embeddings</span>
              <span class="stack-badge">XGBoost</span>
              <span class="stack-badge">LightGBM</span>
              <span class="stack-badge">Scikit-Learn</span>
              <span class="stack-badge">Librosa</span>
            </div>
          </div>
        </div>
      </section>

      <!-- ====================================================================
           TIER 2: LAGOSPROJECT STUDIO (ANDROID & INTERACTIVE SYSTEMS)
           ==================================================================== -->
      <section class="section" id="studio-section" style="border-top: 1px solid rgba(255, 255, 255, 0.05); padding-top: 80px;">
        <div style="max-width: 900px; margin: 0 auto; text-align: center; margin-bottom: 3.5rem;">
          <h2 class="section-title" style="font-size: 2.3rem;">{t['studio_heading']}</h2>
          <p class="section-text" style="font-size: 1.05rem;">{t['studio_intro']}</p>
        </div>

        <!-- Android Apps Grid -->
        <h3 style="font-size: 1.5rem; font-weight: 700; color: var(--accent-yellow); margin-bottom: 1.5rem; text-align: center;">{t['mobile_heading']}</h3>
        <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(320px, 1fr)); gap: 2rem; margin-bottom: 4rem;">
          <!-- Koya Launcher -->
          <div class="glass-card" style="padding: 26px; display: flex; flex-direction: column; justify-content: space-between;">
            <div>
              <div style="display: flex; align-items: center; justify-content: space-between; margin-bottom: 1rem;">
                <span class="repo-category-tag android-mobile">Google Play</span>
                <span style="font-family: var(--font-mono); font-size: 0.75rem; color: var(--text-muted);">Kotlin / Compose</span>
              </div>
              <h3 style="font-size: 1.35rem; font-weight: 700; margin-bottom: 0.75rem; color: var(--text-primary);">{t['koya_title']}</h3>
              <p style="font-size: 0.9rem; color: var(--text-secondary); line-height: 1.5; margin-bottom: 1.25rem;">{t['koya_desc']}</p>
            </div>
            <div style="display: flex; gap: 0.75rem; flex-wrap: wrap;">
              <a href="https://play.google.com/store/apps/details?id=com.lagosproject.koya" target="_blank" rel="noopener noreferrer" class="repo-action-btn playstore">
                <svg viewBox="0 0 24 24"><path d="M3.609 1.814L13.792 12 3.61 22.186a2.02 2.02 0 01-.61-.913V2.727c.175-.37.402-.68.609-.913zm11.235 11.234l2.583 2.584-11.83 6.83 9.247-9.414zm0-2.096L5.597 1.538l11.83 6.83-2.583 2.584zm1.488 1.488l3.14-1.814c.83-.48.83-1.26 0-1.74l-3.14-1.814-1.636 1.636 1.636 1.732z"/></svg>
                <span>Google Play</span>
              </a>
              <a href="https://github.com/lagosproject/koya-launcher" target="_blank" rel="noopener noreferrer" class="repo-action-btn primary">
                <span>GitHub Source</span>
              </a>
            </div>
          </div>

          <!-- Licha TTS -->
          <div class="glass-card" style="padding: 26px; display: flex; flex-direction: column; justify-content: space-between;">
            <div>
              <div style="display: flex; align-items: center; justify-content: space-between; margin-bottom: 1rem;">
                <span class="repo-category-tag android-mobile">Google Play</span>
                <span style="font-family: var(--font-mono); font-size: 0.75rem; color: var(--text-muted);">WebSockets / TTS</span>
              </div>
              <h3 style="font-size: 1.35rem; font-weight: 700; margin-bottom: 0.75rem; color: var(--text-primary);">{t['licha_title']}</h3>
              <p style="font-size: 0.9rem; color: var(--text-secondary); line-height: 1.5; margin-bottom: 1.25rem;">{t['licha_desc']}</p>
            </div>
            <div style="display: flex; gap: 0.75rem; flex-wrap: wrap;">
              <a href="https://play.google.com/store/apps/details?id=com.LakesCorp.TwitchChatTTS" target="_blank" rel="noopener noreferrer" class="repo-action-btn playstore">
                <svg viewBox="0 0 24 24"><path d="M3.609 1.814L13.792 12 3.61 22.186a2.02 2.02 0 01-.61-.913V2.727c.175-.37.402-.68.609-.913zm11.235 11.234l2.583 2.584-11.83 6.83 9.247-9.414zm0-2.096L5.597 1.538l11.83 6.83-2.583 2.584zm1.488 1.488l3.14-1.814c.83-.48.83-1.26 0-1.74l-3.14-1.814-1.636 1.636 1.636 1.732z"/></svg>
                <span>Google Play</span>
              </a>
              <a href="https://github.com/lagosproject/Licha" target="_blank" rel="noopener noreferrer" class="repo-action-btn primary">
                <span>GitHub Source</span>
              </a>
            </div>
          </div>

          <!-- Easy Navigator -->
          <div class="glass-card" style="padding: 26px; display: flex; flex-direction: column; justify-content: space-between;">
            <div>
              <div style="display: flex; align-items: center; justify-content: space-between; margin-bottom: 1rem;">
                <span class="repo-category-tag android-mobile">Google Play</span>
                <span style="font-family: var(--font-mono); font-size: 0.75rem; color: var(--text-muted);">Privacy / Ephemeral</span>
              </div>
              <h3 style="font-size: 1.35rem; font-weight: 700; margin-bottom: 0.75rem; color: var(--text-primary);">{t['easynav_title']}</h3>
              <p style="font-size: 0.9rem; color: var(--text-secondary); line-height: 1.5; margin-bottom: 1.25rem;">{t['easynav_desc']}</p>
            </div>
            <div style="display: flex; gap: 0.75rem; flex-wrap: wrap;">
              <a href="https://play.google.com/store/apps/details?id=appinventor.ai_grmapal2.Navegator" target="_blank" rel="noopener noreferrer" class="repo-action-btn playstore">
                <svg viewBox="0 0 24 24"><path d="M3.609 1.814L13.792 12 3.61 22.186a2.02 2.02 0 01-.61-.913V2.727c.175-.37.402-.68.609-.913zm11.235 11.234l2.583 2.584-11.83 6.83 9.247-9.414zm0-2.096L5.597 1.538l11.83 6.83-2.583 2.584zm1.488 1.488l3.14-1.814c.83-.48.83-1.26 0-1.74l-3.14-1.814-1.636 1.636 1.636 1.732z"/></svg>
                <span>Google Play</span>
              </a>
              <a href="https://github.com/lagosproject/EasyNavigator" target="_blank" rel="noopener noreferrer" class="repo-action-btn primary">
                <span>GitHub Source</span>
              </a>
            </div>
          </div>
        </div>

        <!-- Interactive & Narrative Web -->
        <div class="section-grid">
          <div class="section-info">
            <h3 class="section-subtitle" style="color: var(--accent-red);">{t['creative_heading']}</h3>
            <p class="section-text" style="font-style: italic; border-left: 2px solid var(--accent-red); padding-left: 1rem; color: var(--text-secondary);">
              {t['creative_intro']}
            </p>
            
            <h4 style="font-size: 1.2rem; font-weight: 700; color: var(--text-primary); margin-top: 1.5rem; margin-bottom: 0.5rem;">{t['nodeboard_title']}</h4>
            <p class="section-text">{t['nodeboard_desc']}</p>
            <div style="margin-bottom: 1.5rem;">
              <a href="https://github.com/lagosproject/nodeboard" target="_blank" rel="noopener noreferrer" class="btn btn-red" style="display: inline-flex; padding: 8px 16px; font-size: 0.85rem;">
                <span>View NodeBoard on GitHub &rarr;</span>
              </a>
            </div>

            <h4 style="font-size: 1.2rem; font-weight: 700; color: var(--text-primary); margin-top: 1.5rem; margin-bottom: 0.5rem;">{t['scaperoom_title']}</h4>
            <p class="section-text">{t['scaperoom_desc']}</p>
            <div style="margin-bottom: 1.5rem; display: flex; gap: 0.75rem; flex-wrap: wrap;">
              <a href="https://lagosproject.github.io/Password-System-for-Scape-Rooms" target="_blank" rel="noopener noreferrer" class="btn btn-yellow" style="display: inline-flex; padding: 8px 16px; font-size: 0.85rem;">
                <span>Live Interactive Prop &rarr;</span>
              </a>
              <a href="https://github.com/lagosproject/Password-System-for-Scape-Rooms" target="_blank" rel="noopener noreferrer" class="btn" style="display: inline-flex; padding: 8px 16px; font-size: 0.85rem; background: rgba(255, 255, 255, 0.05); border: 1px solid var(--border-card); color: var(--text-primary);">
                <span>GitHub Source</span>
              </a>
            </div>

            <h4 style="font-size: 1.2rem; font-weight: 700; color: var(--text-primary); margin-top: 1.5rem; margin-bottom: 0.5rem;">{chordslots['title']}</h4>
            <p class="section-text">{chordslots['desc'][lang]}</p>
            <div style="margin-bottom: 1.5rem;">
              <a href="{chordslots['liveDemo']}" class="btn btn-blue" style="display: inline-flex; padding: 8px 16px; font-size: 0.85rem;">
                <span>{t['chordslots_link']}</span>
              </a>
            </div>

            <h4 style="font-size: 1.2rem; font-weight: 700; color: var(--text-primary); margin-top: 1.5rem; margin-bottom: 0.5rem;">{t['singchronized_title']}</h4>
            <p class="section-text">{t['singchronized_desc']}</p>
            <div style="margin-bottom: 1.5rem;">
              <a href="https://github.com/lagosproject/singchronized" target="_blank" rel="noopener noreferrer" class="btn" style="display: inline-flex; padding: 8px 16px; font-size: 0.85rem; background: rgba(255, 255, 255, 0.05); border: 1px solid var(--border-card); color: var(--text-primary);">
                <span>View SingChronized on GitHub &rarr;</span>
              </a>
            </div>
          </div>
          
          <!-- Interactive 3D Voxel Assets Gallery -->
          <div class="card-wrapper" style="flex-direction: column; gap: 1.5rem;">
            <div style="font-family: var(--font-heading); font-size: 0.9rem; font-weight: 700; color: var(--accent-yellow); text-transform: uppercase; align-self: flex-start; letter-spacing: 1px;">
              Voxel Asset Registry
            </div>
            
            <div class="voxel-showcase">
              <a href="https://sketchfab.com/lagosproject" target="_blank" rel="noopener noreferrer" class="voxel-card">
                <span class="voxel-icon">🛵</span>
                <h4 class="voxel-name">Delivery Scooter</h4>
                <span class="voxel-type">Voxel / Vehicle</span>
              </a>
              <a href="https://sketchfab.com/lagosproject" target="_blank" rel="noopener noreferrer" class="voxel-card">
                <span class="voxel-icon">🌲</span>
                <h4 class="voxel-name">Autumn Tree</h4>
                <span class="voxel-type">Voxel / Prop</span>
              </a>
              <a href="https://sketchfab.com/lagosproject" target="_blank" rel="noopener noreferrer" class="voxel-card">
                <span class="voxel-icon">🚥</span>
                <h4 class="voxel-name">Retro Sign</h4>
                <span class="voxel-type">Voxel / Asset</span>
              </a>
              <a href="https://sketchfab.com/lagosproject" target="_blank" rel="noopener noreferrer" class="voxel-card">
                <span class="voxel-icon">🏎️</span>
                <h4 class="voxel-name">Low-poly Car</h4>
                <span class="voxel-type">3D / Vehicle</span>
              </a>
            </div>
            
            <div style="font-size: 0.8rem; color: var(--text-muted); align-self: center;">
              Browse models on <a href="https://sketchfab.com/lagosproject" target="_blank" rel="noopener noreferrer" style="color: var(--accent-yellow); text-decoration: underline;">Sketchfab</a> & <a href="https://www.cgtrader.com/designers/lagosproject" target="_blank" rel="noopener noreferrer" style="color: var(--accent-yellow); text-decoration: underline;">CGTrader</a>
            </div>
          </div>
        </div>
      </section>

      <!-- ====================================================================
           TIER 3: UNIVERSAL REPOSITORY MATRIX
           ==================================================================== -->
      <section class="matrix-section" id="matrix-section">
        <div class="matrix-header">
          <h2 class="section-title" style="font-size: 2.2rem; margin-bottom: 0.75rem;">{t['matrix_heading']}</h2>
          <p class="section-text">{t['matrix_sub'].format(count=len(REPOSITORIES))}</p>
          
          <div class="matrix-search-wrapper">
            <svg class="matrix-search-icon" viewBox="0 0 24 24"><path d="M15.5 14h-.79l-.28-.27A6.471 6.471 0 0 0 16 9.5 6.5 6.5 0 1 0 9.5 16c1.61 0 3.09-.59 4.23-1.57l.27.28v.79l5 4.99L20.49 19l-4.99-5zm-6 0C7.01 14 5 11.99 5 9.5S7.01 5 9.5 5 14 7.01 14 9.5 11.99 14 9.5 14z"/></svg>
            <input type="text" id="matrix-search-input" class="matrix-search-input" placeholder="{t['matrix_search_placeholder']}" autocomplete="off" />
          </div>

          <div class="matrix-filters">
            <button class="filter-btn active" data-filter="all">{t['filter_all']}</button>
            <button class="filter-btn" data-filter="bioinformatics">{t['filter_bio']}</button>
            <button class="filter-btn" data-filter="ai-vision">{t['filter_ai']}</button>
            <button class="filter-btn" data-filter="android-mobile">{t['filter_mobile']}</button>
            <button class="filter-btn" data-filter="web-games">{t['filter_web']}</button>
            <button class="filter-btn" data-filter="tools-utilities">{t['filter_tools']}</button>
          </div>

          <div class="matrix-status-bar">
            <span id="matrix-count">Loading repositories...</span>
            <span>{t['matrix_total'].format(count=len(REPOSITORIES))}</span>
          </div>
        </div>

        <div class="matrix-grid" id="matrix-grid">
          <!-- Dynamically populated by matrix.js -->
        </div>
      </section>

    </main>

    <!-- Navigation Spoke Footer -->
    <footer class="footer">
      <div class="container" style="display: flex; flex-direction: column; gap: 3rem;">
        
        <div class="footer-polymath">
          <!-- Col 1: Research -->
          <div class="footer-col">
            <h4 class="footer-col-title">{t['footer_research']}</h4>
            <div class="footer-links-list">
              <a href="https://orcid.org/0009-0006-1833-1387" target="_blank" rel="noopener noreferrer" class="footer-link-item">
                🧬 ORCID Profile
              </a>
              <a href="https://www.linkedin.com/in/pabloferlagos" target="_blank" rel="noopener noreferrer" class="footer-link-item">
                💼 LinkedIn Profile
              </a>
            </div>
          </div>

          <!-- Col 2: Code & Models -->
          <div class="footer-col">
            <h4 class="footer-col-title">{t['footer_code']}</h4>
            <div class="footer-links-list">
              <a href="https://github.com/lagosproject/" target="_blank" rel="noopener noreferrer" class="footer-link-item">
                💻 GitHub Repositories
              </a>
              <a href="https://huggingface.co/lagosproject" target="_blank" rel="noopener noreferrer" class="footer-link-item">
                🤗 Hugging Face Models
              </a>
              <a href="https://www.kaggle.com/g5fighter" target="_blank" rel="noopener noreferrer" class="footer-link-item">
                📊 Kaggle Data Science
              </a>
            </div>
          </div>

          <!-- Col 3: Creative -->
          <div class="footer-col">
            <h4 class="footer-col-title">{t['footer_creative']}</h4>
            <div class="footer-links-list">
              <a href="https://lagosproject.itch.io/" target="_blank" rel="noopener noreferrer" class="footer-link-item">
                🕹️ itch.io Arcade Games
              </a>
              <a href="https://sketchfab.com/lagosproject" target="_blank" rel="noopener noreferrer" class="footer-link-item">
                📐 Sketchfab 3D Models
              </a>
              <a href="https://pixabay.com/es/users/lagosproject-9947812/" target="_blank" rel="noopener noreferrer" class="footer-link-item">
                📸 Pixabay Photography
              </a>
            </div>
          </div>
        </div>

        <!-- Global Contact Registry -->
        <div class="footer-contact-box">
          <span style="font-family: var(--font-heading); font-weight: 700; font-size: 1.15rem; color: var(--text-primary);">{t['footer_contact']}</span>
          <span style="font-size: 0.95rem; color: var(--text-secondary);">{t['footer_contact_sub']}</span>
          <a href="mailto:pablofdezlagos@gmail.com" class="btn btn-blue" style="padding: 10px 20px; font-size: 0.95rem;" id="footer-contact-btn">
            <svg viewBox="0 0 24 24" style="width: 18px; height: 18px;">
              <path d="M20 4H4c-1.1 0-2 .9-2 2v12c0 1.1.9 2 2 2h16c1.1 0 2-.9 2-2V6c0-1.1-.9-2-2-2zm0 4l-8 5-8-5V6l8 5 8-5v2z"/>
            </svg>
            <span>pablofdezlagos@gmail.com</span>
          </a>
          <a href="{base_prefix}legal.html" style="font-size: 0.85rem; color: var(--text-muted); text-decoration: underline; margin-top: 0.5rem;">
            {t['footer_legal']}
          </a>
        </div>

        <!-- Footer Language Selector -->
        <div class="footer-lang-bar">
          <span style="opacity: 0.8;">🌐</span>
          <a href="{en_link}" class="footer-lang-link {'active' if lang == 'en' else ''}" hreflang="en">English</a>
          <span style="opacity: 0.3;">·</span>
          <a href="{es_link}" class="footer-lang-link {'active' if lang == 'es' else ''}" hreflang="es">Español</a>
          <span style="opacity: 0.3;">·</span>
          <a href="{fr_link}" class="footer-lang-link {'active' if lang == 'fr' else ''}" hreflang="fr">Français</a>
        </div>

        <p class="copyright">{t['footer_copyright']}</p>
      </div>
    </footer>

    <!-- Typewriter Script -->
    <script>
      const parts = {typewriter_json};

      let partIndex = 0;
      let charIndex = 0;
      let isErasing = false;
      const speed = 30;
      const delayVisible = 8000;
      const typewriterElement = document.getElementById("typewriter");

      function typeLoop() {{
        if (!isErasing) {{
          if (partIndex < parts.length) {{
            const part = parts[partIndex];
            let el = typewriterElement.querySelector(`[data-part="${{partIndex}}"]`);
            if (!el) {{
              el = document.createElement("span");
              el.setAttribute("data-part", partIndex);
              if (part.color) {{
                el.style.color = part.color;
                el.style.fontWeight = "600";
              }}
              typewriterElement.appendChild(el);
            }}
            
            el.textContent += part.text.charAt(charIndex);
            charIndex++;
            
            if (charIndex >= part.text.length) {{
              partIndex++;
              charIndex = 0;
            }}
            setTimeout(typeLoop, speed);
          }} else {{
            isErasing = true;
            setTimeout(typeLoop, delayVisible);
          }}
        }} else {{
          let el = typewriterElement.querySelector(`[data-part="${{partIndex - 1}}"]`);
          if (el) {{
            let txt = el.textContent;
            if (txt.length > 0) {{
              el.textContent = txt.substring(0, txt.length - 1);
              setTimeout(typeLoop, speed / 2);
            }} else {{
              el.remove();
              partIndex--;
              if (partIndex > 0) {{
                setTimeout(typeLoop, speed / 2);
              }} else {{
                isErasing = false;
                partIndex = 0;
                charIndex = 0;
                setTimeout(typeLoop, 500);
              }}
            }}
          }} else {{
            isErasing = false;
            partIndex = 0;
            charIndex = 0;
            typewriterElement.innerHTML = "";
            setTimeout(typeLoop, 500);
          }}
        }}
      }}

      function initSangerAnimation() {{
        const canvas = document.getElementById("sanger-canvas");
        if (!canvas) return;
        const ctx = canvas.getContext("2d");
        const seqContainer = document.getElementById("sanger-sequence");
        const badge = document.getElementById("sanger-variant-badge");
        const badgeLabel = document.getElementById("variant-label");
        const glowDot = document.getElementById("variant-glow-dot");
        
        function resizeCanvas() {{
          const rect = canvas.getBoundingClientRect();
          canvas.width = rect.width * window.devicePixelRatio;
          canvas.height = rect.height * window.devicePixelRatio;
          ctx.scale(window.devicePixelRatio, window.devicePixelRatio);
        }}
        resizeCanvas();
        window.addEventListener("resize", resizeCanvas);
        
        const sequence = "ACGTCTCACGCGATCGTCA";
        const mutantIndex = 8;
        const baseSpacing = 52;
        const sigma = 16;
        const colors = [
          "rgba(76, 175, 80, 0.85)",
          "rgba(33, 150, 243, 0.85)",
          "rgba(255, 183, 77, 0.85)",
          "rgba(244, 67, 54, 0.85)"
        ];
        
        let offset = 0;
        const speed = 0.8;
        
        seqContainer.innerHTML = "";
        for (let i = 0; i < sequence.length; i++) {{
          const span = document.createElement("span");
          span.textContent = sequence[i];
          if (i === mutantIndex) {{
            span.classList.add("mutant-text");
            span.textContent = "Y";
          }}
          seqContainer.appendChild(span);
        }}
        const spanElements = seqContainer.querySelectorAll("span");
        
        function drawPeaks() {{
          const width = canvas.width / window.devicePixelRatio;
          const height = canvas.height / window.devicePixelRatio;
          const centerY = height - 40;
          
          ctx.clearRect(0, 0, width, height);
          
          ctx.strokeStyle = "rgba(255, 255, 255, 0.05)";
          ctx.lineWidth = 1;
          ctx.beginPath();
          ctx.moveTo(0, centerY);
          ctx.lineTo(width, centerY);
          ctx.stroke();
          
          ctx.strokeStyle = "rgba(255, 255, 255, 0.15)";
          ctx.setLineDash([4, 4]);
          ctx.beginPath();
          ctx.moveTo(width / 2, 10);
          ctx.lineTo(width / 2, height - 10);
          ctx.stroke();
          ctx.setLineDash([]);
          
          const totalWidth = sequence.length * baseSpacing;
          const startIdx = Math.floor((offset - width / 2 - 100) / baseSpacing);
          const endIdx = Math.ceil((offset + width / 2 + 100) / baseSpacing);
          
          for (let n = 0; n < 4; n++) {{
            ctx.strokeStyle = colors[n];
            ctx.lineWidth = 2;
            ctx.beginPath();
            
            let first = true;
            for (let x = 0; x <= width; x += 2) {{
              let peakY = 0;
              for (let i = startIdx; i <= endIdx; i++) {{
                const actualIndex = ((i % sequence.length) + sequence.length) % sequence.length;
                const char = sequence[actualIndex];
                const peakX = i * baseSpacing - offset + width / 2;
                const dist = x - peakX;
                const factor = Math.exp(- (dist * dist) / (2 * sigma * sigma));
                let val = 4;
                if (actualIndex === mutantIndex) {{
                  if (n === 1 || n === 3) val = 65;
                }} else {{
                  if (char === 'A' && n === 0) val = 95;
                  if (char === 'C' && n === 1) val = 95;
                  if (char === 'G' && n === 2) val = 95;
                  if (char === 'T' && n === 3) val = 95;
                }}
                peakY += val * factor;
              }}
              peakY += Math.sin(x * 0.08 + offset * 0.04) * 1.5 + 2;
              const drawY = centerY - peakY;
              if (first) {{
                ctx.moveTo(x, drawY);
                first = false;
              }} else {{
                ctx.lineTo(x, drawY);
              }}
            }}
            ctx.stroke();
          }}
        }}
        
        let animId = null;
        let isVisible = false;

        function renderFrame() {{
          const totalWidth = sequence.length * baseSpacing;
          offset = (offset + speed) % totalWidth;
          drawPeaks();
          
          const width = canvas.width / window.devicePixelRatio;
          let activeIndex = -1;
          
          spanElements.forEach((span, idx) => {{
            let peakX = idx * baseSpacing - offset + width / 2;
            while (peakX < -baseSpacing) peakX += totalWidth;
            while (peakX > width + baseSpacing) peakX -= totalWidth;
            span.style.left = `${{peakX}}px`;
            
            const dist = Math.abs(peakX - width / 2);
            if (dist < baseSpacing / 2) {{
              span.classList.add("active");
              span.style.transform = "translateX(-50%) scale(1.3)";
              activeIndex = idx;
            }} else {{
              span.classList.remove("active");
              span.style.transform = "translateX(-50%) scale(1)";
            }}
            
            if (peakX < 10 || peakX > width - 10) {{
              span.style.opacity = "0";
            }} else {{
              span.style.opacity = (dist < baseSpacing / 2) ? "1" : "0.4";
            }}
          }});
          
          if (activeIndex === mutantIndex) {{
            badge.classList.add("mutant");
            badgeLabel.textContent = "🧬 Variant: NM_000251.3(LDLR):c.682C>T (p.Arg228Cys)";
            glowDot.className = "pulse-red-glow";
          }} else if (activeIndex >= 0) {{
            badge.classList.remove("mutant");
            const char = sequence[activeIndex];
            badgeLabel.textContent = `🧬 Sequencing: NM_000251.3:c.${{674 + activeIndex}}${{char}} (Wildtype)`;
            glowDot.className = "pulse-blue-glow";
          }} else {{
            badge.classList.remove("mutant");
            badgeLabel.textContent = "🧬 Sequencing...";
            glowDot.className = "pulse-blue-glow";
          }}
          
          if (isVisible) {{
            animId = requestAnimationFrame(renderFrame);
          }}
        }}

        const observer = new IntersectionObserver((entries) => {{
          entries.forEach(entry => {{
            if (entry.isIntersecting) {{
              isVisible = true;
              if (!animId) animId = requestAnimationFrame(renderFrame);
            }} else {{
              isVisible = false;
              if (animId) {{
                cancelAnimationFrame(animId);
                animId = null;
              }}
            }}
          }});
        }}, {{ threshold: 0.05 }});

        observer.observe(canvas);
      }}

      function initPipelineAnimation() {{
        const flowContainer = document.querySelector(".ensemble-flow");
        if (!flowContainer) return;
        const layers = flowContainer.querySelectorAll(".ensemble-layer");
        const arrows = flowContainer.querySelectorAll(".ensemble-arrow");
        let currentStep = 0;
        const totalSteps = layers.length;
        flowContainer.classList.add("animating");
        
        function highlightStep() {{
          layers.forEach((layer, idx) => {{
            if (idx === currentStep) layer.classList.add("active");
            else layer.classList.remove("active");
          }});
          arrows.forEach((arrow, idx) => {{
            if (idx === currentStep) arrow.classList.add("active");
            else arrow.classList.remove("active");
          }});
          currentStep = (currentStep + 1) % totalSteps;
        }}
        highlightStep();
        setInterval(highlightStep, 2500);
      }}

      function initHeroTitleTilt() {{
        const title = document.querySelector(".hero-title-3d");
        if (!title) return;
        window.addEventListener("mousemove", (e) => {{
          const rect = title.getBoundingClientRect();
          const titleCenterX = rect.left + rect.width / 2;
          const titleCenterY = rect.top + rect.height / 2;
          const deltaX = e.clientX - titleCenterX;
          const deltaY = e.clientY - titleCenterY;
          const maxRotationX = 18;
          const maxRotationY = 22;
          const rangeX = window.innerWidth / 2;
          const rangeY = window.innerHeight / 2;
          const percentX = Math.max(-1, Math.min(1, deltaX / rangeX));
          const percentY = Math.max(-1, Math.min(1, deltaY / rangeY));
          title.style.transform = `rotateX(${{-percentY * maxRotationX}}deg) rotateY(${{percentX * maxRotationY}}deg)`;
        }});
        window.addEventListener("mouseleave", () => {{
          title.style.transform = "rotateX(0deg) rotateY(0deg)";
        }});
      }}

      document.addEventListener("DOMContentLoaded", () => {{
        setTimeout(typeLoop, 1000);
        initSangerAnimation();
        initPipelineAnimation();
        initHeroTitleTilt();
      }});
    </script>
  </body>
</html>"""
    return html

def build_all():
    print("Building English index.html...")
    en_html = render_page("en")
    with open("index.html", "w", encoding="utf-8") as f:
        f.write(en_html)

    os.makedirs("es", exist_ok=True)
    print("Building Spanish es/index.html...")
    es_html = render_page("es")
    with open("es/index.html", "w", encoding="utf-8") as f:
        f.write(es_html)

    os.makedirs("fr", exist_ok=True)
    print("Building French fr/index.html...")
    fr_html = render_page("fr")
    with open("fr/index.html", "w", encoding="utf-8") as f:
        f.write(fr_html)

    print("Generating sitemap.xml with multilingual hreflang annotations...")
    sitemap = """<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"
        xmlns:xhtml="http://www.w3.org/1999/xhtml">
  <!-- English Default Root -->
  <url>
    <loc>https://lagosproject.github.io/</loc>
    <xhtml:link rel="alternate" hreflang="x-default" href="https://lagosproject.github.io/"/>
    <xhtml:link rel="alternate" hreflang="en" href="https://lagosproject.github.io/"/>
    <xhtml:link rel="alternate" hreflang="es" href="https://lagosproject.github.io/es/"/>
    <xhtml:link rel="alternate" hreflang="fr" href="https://lagosproject.github.io/fr/"/>
    <lastmod>2026-10-01</lastmod>
    <changefreq>weekly</changefreq>
    <priority>1.0</priority>
  </url>
  <!-- Spanish Localization -->
  <url>
    <loc>https://lagosproject.github.io/es/</loc>
    <xhtml:link rel="alternate" hreflang="x-default" href="https://lagosproject.github.io/"/>
    <xhtml:link rel="alternate" hreflang="en" href="https://lagosproject.github.io/"/>
    <xhtml:link rel="alternate" hreflang="es" href="https://lagosproject.github.io/es/"/>
    <xhtml:link rel="alternate" hreflang="fr" href="https://lagosproject.github.io/fr/"/>
    <lastmod>2026-10-01</lastmod>
    <changefreq>weekly</changefreq>
    <priority>0.9</priority>
  </url>
  <!-- French Localization -->
  <url>
    <loc>https://lagosproject.github.io/fr/</loc>
    <xhtml:link rel="alternate" hreflang="x-default" href="https://lagosproject.github.io/"/>
    <xhtml:link rel="alternate" hreflang="en" href="https://lagosproject.github.io/"/>
    <xhtml:link rel="alternate" hreflang="es" href="https://lagosproject.github.io/es/"/>
    <xhtml:link rel="alternate" hreflang="fr" href="https://lagosproject.github.io/fr/"/>
    <lastmod>2026-10-01</lastmod>
    <changefreq>weekly</changefreq>
    <priority>0.9</priority>
  </url>
  <!-- Live Interactive Tools -->
  <url>
    <loc>https://lagosproject.github.io/DNAEmbeddings/</loc>
    <lastmod>2026-10-01</lastmod>
    <changefreq>monthly</changefreq>
    <priority>0.85</priority>
  </url>
  <url>
    <loc>https://lagosproject.github.io/Password-System-for-Scape-Rooms/</loc>
    <lastmod>2026-10-01</lastmod>
    <changefreq>monthly</changefreq>
    <priority>0.8</priority>
  </url>
  <!-- Profiles Hub -->
  <url>
    <loc>https://lagosproject.github.io/profiles/</loc>
    <lastmod>2026-10-01</lastmod>
    <changefreq>monthly</changefreq>
    <priority>0.8</priority>
  </url>
  <!-- Application Legal & Privacy Disclosures -->
  <url>
    <loc>https://lagosproject.github.io/legal.html</loc>
    <lastmod>2026-10-01</lastmod>
    <changefreq>monthly</changefreq>
    <priority>0.5</priority>
  </url>
</urlset>
"""
    with open("sitemap.xml", "w", encoding="utf-8") as f:
        f.write(sitemap)

    # 5. Write data/repositories.js
    with open("data/repositories.js", "w", encoding="utf-8") as f:
        f.write("window.REPOSITORIES_DATA = " + json.dumps(REPOSITORIES, ensure_ascii=False) + ";")

    print(f"Site build complete! Generated pages with {len(REPOSITORIES)} repositories.")

if __name__ == "__main__":
    build_all()
