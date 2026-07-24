// ====== 幼小衔接 APP ======

const app = {
    currentTab: 'home',
    currentCategory: 'all',
    currentResourceTag: 'all',
    checklistScore: 0,
    checklistTotal: 0,
    init() {
        this.renderHomeCategories();
        this.renderHomeGuides();
        this.renderCurriculum();
        this.renderGuides();
        this.renderResources();
        this.renderChecklist();
        // Default tab
        this.switchTab('home');
    },

    // ========== Navigation ==========
    switchTab(tab) {
        this.currentTab = tab;
        // Update pages
        document.querySelectorAll('.page').forEach(p => p.classList.remove('active'));
        const page = document.getElementById('page-' + tab);
        if (page) page.classList.add('active');
        // Update nav: only main tabs have nav items
        document.querySelectorAll('.nav-item').forEach(n => n.classList.remove('active'));
        const mainTabs = ['home', 'curriculum', 'resources', 'mine'];
        if (mainTabs.includes(tab)) {
            const navItem = document.querySelector(`.nav-item[data-page="${tab}"]`);
            if (navItem) navItem.classList.add('active');
        }
        // Scroll to top
        window.scrollTo(0, 0);
    },

    navigateTo(page) {
        const validPages = ['home', 'curriculum', 'guide', 'resources', 'precheck', 'mine'];
        if (validPages.includes(page)) {
            this.switchTab(page);
        }
    },

    // ========== Home Page ==========
    renderHomeCategories() {
        const container = document.getElementById('home-categories');
        if (!container) return;
        const cats = window.CURRICULUM.categories.slice(0, 4);
        container.innerHTML = cats.map(c => `
            <div class="cat-card" onclick="app.showCategory('${c.id}')">
                <span class="cat-icon">${c.icon}</span>
                <div class="cat-info">
                    <div class="cat-name">${c.name}</div>
                    <div class="cat-desc">${c.description}</div>
                </div>
            </div>
        `).join('');
    },

    renderHomeGuides() {
        const container = document.getElementById('home-guides');
        if (!container) return;
        const guides = window.GUIDES.guides.slice(0, 3);
        container.innerHTML = guides.map(g => `
            <div class="guide-card" onclick="app.showGuide('${g.id}')">
                <span class="gc-icon">${g.icon}</span>
                <div class="gc-info">
                    <div class="gc-title">${g.title}</div>
                    <div class="gc-summary">${g.summary}</div>
                </div>
                <span class="gc-arrow">→</span>
            </div>
        `).join('');
    },

    // ========== Curriculum Page ==========
    renderCurriculum() {
        this.renderCategoryTabs();
        this.showCategory('all');
    },

    renderCategoryTabs() {
        const container = document.getElementById('category-tabs');
        if (!container) return;
        const tabs = [
            { id: 'all', name: '全部', icon: '🎒' },
            ...window.CURRICULUM.categories.map(c => ({ id: c.id, name: c.icon + ' ' + c.name }))
        ];
        container.innerHTML = tabs.map(t => `
            <div class="cat-tab${t.id === 'all' ? ' active' : ''}" data-cat="${t.id}" onclick="app.showCategory('${t.id}')">${t.name}</div>
        `).join('');
    },

    showCategory(catId) {
        this.currentCategory = catId;
        // Update tab styles using data attribute
        document.querySelectorAll('.cat-tab').forEach(t => {
            t.classList.remove('active');
            if (t.getAttribute('data-cat') === catId) t.classList.add('active');
        });

        // Filter subjects
        let subjects = [];
        if (catId === 'all') {
            window.CURRICULUM.categories.forEach(c => {
                c.subjects.forEach(s => subjects.push({ ...s, categoryName: c.name, categoryColor: c.color }));
            });
        } else {
            const cat = window.CURRICULUM.categories.find(c => c.id === catId);
            if (cat) {
                cat.subjects.forEach(s => subjects.push({ ...s, categoryName: cat.name, categoryColor: cat.color }));
            }
        }

        const container = document.getElementById('subject-list');
        if (!container) return;
        container.innerHTML = subjects.map(s => `
            <div class="subject-card" onclick="app.showSubjectDetail('${s.id}')">
                <span class="sub-icon">${s.icon}</span>
                <div class="sub-info">
                    <div class="sub-name">${s.name}</div>
                    <div class="sub-summary">${s.summary}</div>
                </div>
                <span class="sub-age">${s.age}</span>
            </div>
        `).join('');
    },

    showSubjectDetail(subjectId) {
        let subject = null;
        window.CURRICULUM.categories.forEach(c => {
            const found = c.subjects.find(s => s.id === subjectId);
            if (found) subject = { ...found, categoryName: c.name, categoryColor: c.color };
        });
        if (!subject) return;

        const body = document.getElementById('modal-body');
        body.innerHTML = `
            <h3>${subject.icon} ${subject.name}</h3>
            <span class="detail-age">${subject.age}</span>
            <div class="detail-goal"><strong>🎯 学习目标：</strong>${subject.detail.goal}</div>
            <h4>📋 学习内容</h4>
            <ul>${subject.detail.content.map(c => `<li>${c}</li>`).join('')}</ul>
            <div class="parent-tip"><strong>💡 给家长的建议：</strong>${subject.detail.parentGuide}</div>
        `;
        this.openModal();
    },

    // ========== Guide Page ==========
    renderGuides() {
        const container = document.getElementById('guide-list');
        if (!container) return;
        container.innerHTML = window.GUIDES.guides.map(g => `
            <div class="guide-item" onclick="app.showGuide('${g.id}')">
                <div class="gi-header">
                    <span class="gi-icon">${g.icon}</span>
                    <span class="gi-title">${g.title}</span>
                    <span class="gi-category">${g.category}</span>
                </div>
                <div class="gi-summary">${g.summary}</div>
            </div>
        `).join('');
    },

    showGuide(guideId) {
        const guide = window.GUIDES.guides.find(g => g.id === guideId);
        if (!guide) return;

        const body = document.getElementById('modal-body');
        let html = `<h3>${guide.icon} ${guide.title}</h3>`;
        html += `<span class="detail-age" style="background:#F3E5F5;color:#6A1B9A;">${guide.category}</span>`;

        guide.content.forEach(block => {
            if (block.type === 'heading') {
                html += `<div class="guide-heading">${block.text}</div>`;
            } else if (block.type === 'paragraph') {
                html += `<div class="guide-text">${block.text}</div>`;
            } else if (block.type === 'list') {
                html += `<ul class="guide-list">${block.items.map(i => `<li>${i}</li>`).join('')}</ul>`;
            }
        });

        body.innerHTML = html;
        this.openModal();
    },

    // ========== Resource Page ==========
    renderResources() {
        this.renderResourceTags();
        this.filterResources('all');
    },

    renderResourceTags() {
        const container = document.getElementById('resource-tags');
        if (!container) return;
        const tags = ['全部', '语文', '数学', '英语', '习惯', '能力', '综合'];
        container.innerHTML = tags.map(t => `
            <div class="res-tag${t === '全部' ? ' active' : ''}" onclick="app.filterResources('${t === '全部' ? 'all' : t}')">${t}</div>
        `).join('');
    },

    filterResources(tag) {
        this.currentResourceTag = tag;
        document.querySelectorAll('.res-tag').forEach(t => t.classList.remove('active'));
        const tagText = tag === 'all' ? '全部' : tag;
        document.querySelectorAll('.res-tag').forEach(t => {
            if (t.textContent === tagText) t.classList.add('active');
        });

        const resources = tag === 'all'
            ? window.DOWNLOADS.resources
            : window.DOWNLOADS.resources.filter(r => r.category === tag);

        const container = document.getElementById('resource-list');
        if (!container) return;
        container.innerHTML = resources.map(r => `
            <div class="resource-item">
                <span class="ri-icon">${r.icon}</span>
                <div class="ri-info">
                    <div class="ri-title">${r.title}</div>
                    <div class="ri-meta">${r.type} · ${r.size} · ${r.description}</div>
                </div>
                <button class="ri-download${r.coming ? ' coming' : ''}" ${!r.coming ? `onclick="app.downloadResource('${r.id}')"` : ''}>${r.coming ? '即将上线' : '下载'}</button>
            </div>
        `).join('');
    },

    downloadResource(resId) {
        const res = window.DOWNLOADS.resources.find(r => r.id === resId);
        if (!res || res.coming) {
            alert('该资源即将上线，敬请期待！');
            return;
        }
        // Placeholder: trigger download
        alert('下载功能开发中，即将上线！');
    },

    // ========== Precheck Page ==========
    renderChecklist() {
        const container = document.getElementById('checklist');
        if (!container) return;

        const categories = [
            { name: '🧒 自理能力', items: ['能独立上厕所（擦屁股、冲水、洗手）', '能自己穿脱外套和鞋子', '能整理书包和文具', '能保管好自己的物品', '能独立吃饭（30分钟内吃完）'] },
            { name: '📚 学习准备', items: ['会写自己的名字', '能安静坐好20分钟以上', '能听懂并执行指令', '认识10个以上常用汉字', '能数1-20并理解数量含义'] },
            { name: '🗣️ 社交表达', items: ['能用完整句子表达需求', '见到老师和同学会打招呼', '能说出家庭住址和家长电话', '会使用礼貌用语', '能和小伙伴轮流、分享'] },
            { name: '⏰ 作息习惯', items: ['晚上9点前能够入睡', '早上7:30前能够起床', '每天有固定的阅读时间', '每天使用电子产品不超过30分钟'] }
        ];

        let html = '';
        this.checklistTotal = 0;
        categories.forEach(cat => {
            html += `<div class="check-category"><h3>${cat.name}</h3>`;
            cat.items.forEach((item, idx) => {
                const id = `check-${this.checklistTotal}`;
                html += `
                    <div class="check-item" id="${id}" onclick="app.toggleCheck('${id}')">
                        <div class="check-box">✓</div>
                        <span class="check-label">${item}</span>
                    </div>`;
                this.checklistTotal++;
            });
            html += `</div>`;
        });

        html += `
            <div class="check-summary" id="check-summary">
                <div class="score" id="check-score">0</div>
                <div class="score-label">/ ${this.checklistTotal} 项已达标</div>
                <div class="score-tip" id="check-tip">逐项检查，看看还有哪些需要准备的</div>
            </div>`;

        container.innerHTML = html;
        this.checklistScore = 0;
    },

    toggleCheck(id) {
        const el = document.getElementById(id);
        if (!el) return;
        const wasChecked = el.classList.contains('checked');
        if (wasChecked) {
            el.classList.remove('checked');
            this.checklistScore--;
        } else {
            el.classList.add('checked');
            this.checklistScore++;
        }
        this.updateCheckScore();
    },

    updateCheckScore() {
        const scoreEl = document.getElementById('check-score');
        const tipEl = document.getElementById('check-tip');
        if (!scoreEl || !tipEl) return;
        scoreEl.textContent = this.checklistScore;

        const ratio = this.checklistScore / this.checklistTotal;
        let tip = '';
        if (ratio >= 0.9) tip = '🎉 太棒了！孩子已经做好了充分的入学准备！';
        else if (ratio >= 0.7) tip = '👍 大部分已达标，继续加油，针对未达标项重点准备。';
        else if (ratio >= 0.5) tip = '📋 还有进步空间，建议从现在开始有针对性地练习。';
        else tip = '💪 没关系，入学前的每一天都是准备的时间，现在开始正好！';
        tipEl.textContent = tip;
    },

    // ========== Modal ==========
    openModal() {
        const modal = document.getElementById('modal');
        if (modal) modal.classList.add('open');
    },

    closeModal() {
        const modal = document.getElementById('modal');
        if (modal) modal.classList.remove('open');
    }
};

// ====== Global functions for onclick handlers ======
function switchTab(tab) { app.switchTab(tab); }
function navigateTo(page) {
    app.navigateTo(page);
}
function closeModal() { app.closeModal(); }

// ====== Init ======
document.addEventListener('DOMContentLoaded', () => app.init());

// ====== Close modal on overlay click ======
document.addEventListener('click', (e) => {
    if (e.target.classList.contains('modal-overlay')) {
        app.closeModal();
    }
});

// ====== Close modal on Escape ======
document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') app.closeModal();
});
