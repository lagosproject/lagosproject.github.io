// Open-Source Repository Matrix - LagosProject
(function() {
  let allRepos = [];
  let currentFilter = 'all';
  let searchQuery = '';
  const currentLang = document.documentElement.lang || 'en';

  const categoryLabels = {
    en: {
      bioinformatics: 'Bioinformatics',
      'ai-vision': 'AI & Vision',
      'android-mobile': 'Android & Mobile',
      'web-games': 'Web & Gaming',
      'tools-utilities': 'Utilities'
    },
    es: {
      bioinformatics: 'Bioinformática',
      'ai-vision': 'IA y Visión',
      'android-mobile': 'Android y Móvil',
      'web-games': 'Web y Juegos',
      'tools-utilities': 'Utilidades'
    },
    fr: {
      bioinformatics: 'Bio-informatique',
      'ai-vision': 'IA & Vision',
      'android-mobile': 'Android & Mobile',
      'web-games': 'Web & Jeux',
      'tools-utilities': 'Utilitaires'
    }
  };

  const uiLabels = {
    en: {
      source: 'Source Code',
      demo: 'Live Demo',
      playstore: 'Google Play',
      paper: 'Read Paper',
      hf: 'Hugging Face',
      showing: 'Showing {count} of {total} repositories',
      empty: 'No repositories found matching your query.'
    },
    es: {
      source: 'Código Fuente',
      demo: 'Demo en Vivo',
      playstore: 'Google Play',
      paper: 'Leer Artículo',
      hf: 'Hugging Face',
      showing: 'Mostrando {count} de {total} repositorios',
      empty: 'No se encontraron repositorios con ese criterio.'
    },
    fr: {
      source: 'Code Source',
      demo: 'Démo en Direct',
      playstore: 'Google Play',
      paper: 'Lire l\'Article',
      hf: 'Hugging Face',
      showing: '{count} sur {total} dépôts affichés',
      empty: 'Aucun dépôt ne correspond à votre recherche.'
    }
  };

  const labels = uiLabels[currentLang] || uiLabels.en;
  const catNames = categoryLabels[currentLang] || categoryLabels.en;

  // Language auto-detection suggestion toast
  function checkLanguagePreference() {
    try {
      const userPref = localStorage.getItem('lagos_lang_choice');
      if (userPref) return;

      const browserLang = (navigator.language || navigator.userLanguage || '').toLowerCase();
      let targetLang = null;
      let promptMsg = '';
      let btnText = '';
      let targetUrl = '';

      if (browserLang.startsWith('es') && currentLang !== 'es') {
        targetLang = 'es';
        promptMsg = '¿Prefieres ver el sitio web en español?';
        btnText = 'Cambiar a Español';
        targetUrl = currentLang === 'en' ? 'es/' : '../es/';
      } else if (browserLang.startsWith('fr') && currentLang !== 'fr') {
        targetLang = 'fr';
        promptMsg = 'Consulter le site en français ?';
        btnText = 'Passer en Français';
        targetUrl = currentLang === 'en' ? 'fr/' : '../fr/';
      }

      if (!targetLang) return;

      const banner = document.createElement('div');
      banner.id = 'lang-suggest-banner';
      banner.style.cssText = `
        position: fixed;
        bottom: 24px;
        right: 24px;
        z-index: 9999;
        background: rgba(18, 20, 26, 0.95);
        border: 1px solid var(--accent-blue);
        box-shadow: 0 10px 30px rgba(0, 163, 255, 0.25);
        backdrop-filter: blur(10px);
        padding: 12px 18px;
        border-radius: 12px;
        display: flex;
        align-items: center;
        gap: 12px;
        font-size: 0.85rem;
        color: var(--text-primary);
        font-family: var(--font-sans);
      `;
      banner.innerHTML = `
        <span>🌐 ${promptMsg}</span>
        <a href="${targetUrl}" id="lang-accept-btn" style="
          background: var(--accent-blue-gradient);
          color: #fff;
          padding: 6px 14px;
          border-radius: 8px;
          text-decoration: none;
          font-weight: 600;
          font-size: 0.8rem;
        ">${btnText}</a>
        <button id="lang-dismiss-btn" style="
          background: transparent;
          border: none;
          color: var(--text-muted);
          cursor: pointer;
          font-size: 1.1rem;
          padding: 2px 6px;
          line-height: 1;
        ">✕</button>
      `;
      document.body.appendChild(banner);

      document.getElementById('lang-accept-btn').addEventListener('click', () => {
        localStorage.setItem('lagos_lang_choice', targetLang);
      });
      document.getElementById('lang-dismiss-btn').addEventListener('click', () => {
        localStorage.setItem('lagos_lang_choice', 'dismissed');
        banner.remove();
      });
    } catch (e) {
      console.warn('Language suggestion check bypassed', e);
    }
  }

  async function loadRepos() {
    try {
      const dataUrl = document.documentElement.lang === 'en' ? 'data/repositories.json' : '../data/repositories.json';
      const res = await fetch(dataUrl);
      if (!res.ok) throw new Error('Network error loading data');
      allRepos = await res.json();
    } catch (e) {
      if (window.REPOSITORIES_DATA) {
        allRepos = window.REPOSITORIES_DATA;
      }
    }
    initMatrix();
    checkLanguagePreference();
  }

  function initMatrix() {
    const searchInput = document.getElementById('matrix-search-input');
    const filterButtons = document.querySelectorAll('.filter-btn');

    if (searchInput) {
      searchInput.addEventListener('input', (e) => {
        searchQuery = e.target.value.toLowerCase().trim();
        render();
      });
    }

    filterButtons.forEach(btn => {
      btn.addEventListener('click', () => {
        filterButtons.forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        currentFilter = btn.getAttribute('data-filter') || 'all';
        render();
      });
    });

    render();
  }

  function filterRepos() {
    return allRepos.filter(repo => {
      if (currentFilter !== 'all' && repo.category !== currentFilter) {
        return false;
      }

      if (!searchQuery) return true;

      const titleMatch = (repo.title || '').toLowerCase().includes(searchQuery);
      const nameMatch = (repo.name || '').toLowerCase().includes(searchQuery);
      const descObj = repo.desc || {};
      const descMatch = (descObj[currentLang] || descObj.en || '').toLowerCase().includes(searchQuery);
      const langMatch = (repo.language || '').toLowerCase().includes(searchQuery);
      const topicsMatch = (repo.topics || []).some(t => t.toLowerCase().includes(searchQuery));
      const frameworkMatch = (repo.frameworks || []).some(f => f.toLowerCase().includes(searchQuery));

      return titleMatch || nameMatch || descMatch || langMatch || topicsMatch || frameworkMatch;
    });
  }

  function render() {
    const grid = document.getElementById('matrix-grid');
    const counter = document.getElementById('matrix-count');
    if (!grid) return;

    const filtered = filterRepos();

    if (counter) {
      counter.textContent = labels.showing.replace('{count}', filtered.length).replace('{total}', allRepos.length);
    }

    if (filtered.length === 0) {
      grid.innerHTML = `
        <div style="grid-column: 1 / -1; text-align: center; padding: 3rem 1rem; color: var(--text-muted); font-family: var(--font-mono);">
          <p>${labels.empty}</p>
        </div>
      `;
      return;
    }

    grid.innerHTML = filtered.map(repo => {
      const descText = (repo.desc && (repo.desc[currentLang] || repo.desc.en)) || '';
      const catClass = repo.category || 'tools-utilities';
      const catDisplayName = catNames[repo.category] || repo.category;

      let actions = '';
      if (repo.github) {
        actions += `
          <a href="${repo.github}" target="_blank" rel="noopener noreferrer" class="repo-action-btn primary" title="View Source on GitHub">
            <svg viewBox="0 0 24 24"><path d="M12 0C5.37 0 0 5.37 0 12c0 5.31 3.435 9.795 8.205 11.385.6.105.825-.255.825-.57 0-.285-.015-1.23-.015-2.235-3.015.555-3.795-.735-4.035-1.41-.135-.345-.72-1.41-1.23-1.695-.42-.225-1.02-.78-.015-.795.945-.015 1.62.87 1.845 1.23 1.08 1.815 2.805 1.305 3.495.99.105-.78.42-1.305.765-1.605-2.67-.3-5.46-1.335-5.46-5.925 0-1.305.465-2.385 1.23-3.225-.12-.3-.54-1.53.12-3.18 0 0 1.005-.315 3.3 1.23.96-.27 1.98-.405 3-.405s2.04.135 3 .405c2.295-1.56 3.3-1.23 3.3-1.23.66 1.65.24 2.88.12 3.18.765.84 1.23 1.905 1.23 3.225 0 4.605-2.805 5.625-5.475 5.925.435.375.81 1.095.81 2.22 0 1.605-.015 2.895-.015 3.3 0 .315.225.69.825.57A12.02 12.02 0 0024 12c0-6.63-5.37-12-12-12z"/></svg>
            <span>${labels.source}</span>
          </a>
        `;
      }
      if (repo.liveDemo) {
        actions += `
          <a href="${repo.liveDemo}" target="_blank" rel="noopener noreferrer" class="repo-action-btn" title="Live Web App">
            <svg viewBox="0 0 24 24"><path d="M19 19H5V5h7V3H5c-1.11 0-2 .9-2 2v14c0 1.1.89 2 2 2h14c1.1 0 2-.9 2-2v-7h-2v7zM14 3v2h3.59l-9.83 9.83 1.41 1.41L19 6.41V10h2V3h-7z"/></svg>
            <span>${labels.demo}</span>
          </a>
        `;
      }
      if (repo.playStore) {
        actions += `
          <a href="${repo.playStore}" target="_blank" rel="noopener noreferrer" class="repo-action-btn playstore" title="Google Play Store">
            <svg viewBox="0 0 24 24"><path d="M3.609 1.814L13.792 12 3.61 22.186a2.02 2.02 0 01-.61-.913V2.727c.175-.37.402-.68.609-.913zm11.235 11.234l2.583 2.584-11.83 6.83 9.247-9.414zm0-2.096L5.597 1.538l11.83 6.83-2.583 2.584zm1.488 1.488l3.14-1.814c.83-.48.83-1.26 0-1.74l-3.14-1.814-1.636 1.636 1.636 1.732z"/></svg>
            <span>${labels.playstore}</span>
          </a>
        `;
      }
      if (repo.hfModel) {
        actions += `
          <a href="${repo.hfModel}" target="_blank" rel="noopener noreferrer" class="repo-action-btn" style="color: #f59e0b; border-color: rgba(245, 158, 11, 0.3); background: rgba(245, 158, 11, 0.08);" title="Hugging Face Model">
            <span>🤗 ${labels.hf}</span>
          </a>
        `;
      }
      if (repo.paperUrl) {
        actions += `
          <a href="${repo.paperUrl}" target="_blank" rel="noopener noreferrer" class="repo-action-btn" title="Published Paper / DOI">
            <svg viewBox="0 0 24 24"><path d="M14 2H6c-1.1 0-1.99.9-1.99 2L4 20c0 1.1.89 2 1.99 2H18c1.1 0 2-.9 2-2V8l-6-6zm2 16H8v-2h8v2zm0-4H8v-2h8v2zm-3-5V3.5L18.5 9H13z"/></svg>
            <span>${labels.paper}</span>
          </a>
        `;
      }

      const topicsPills = (repo.topics || []).slice(0, 4).map(t => `<span class="repo-topic-pill">#${t}</span>`).join('');
      const langBadge = repo.language ? `<span class="repo-topic-pill" style="color: var(--accent-blue); background: rgba(0, 163, 255, 0.08); font-weight: 600;">${repo.language}</span>` : '';

      return `
        <article class="repo-card" data-category="${repo.category}">
          <div class="repo-card-top">
            <div class="repo-card-meta">
              <span class="repo-category-tag ${catClass}">${catDisplayName}</span>
              ${repo.stars > 0 ? `
                <span class="repo-stars-badge" title="${repo.stars} GitHub stars">
                  <svg viewBox="0 0 24 24"><path d="M12 17.27L18.18 21l-1.64-7.03L22 9.24l-7.19-.61L12 2 9.19 8.63 2 9.24l5.46 4.73L5.82 21z"/></svg>
                  ${repo.stars}
                </span>
              ` : ''}
            </div>
            <h3 class="repo-card-title">${repo.title || repo.name}</h3>
            <p class="repo-card-desc">${descText}</p>
            <div class="repo-card-topics">
              ${langBadge}
              ${topicsPills}
            </div>
          </div>
          <div class="repo-card-actions">
            ${actions}
          </div>
        </article>
      `;
    }).join('');
  }

  document.addEventListener('DOMContentLoaded', loadRepos);
})();
