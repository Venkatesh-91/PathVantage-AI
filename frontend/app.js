document.addEventListener('DOMContentLoaded', () => {
    // --- Elements ---
    const tabs = document.querySelectorAll('.tab-btn');
    const tabContents = document.querySelectorAll('.tab-content');
    
    const analyzeSkillsBtn = document.getElementById('analyze-skills-btn');
    const skillsTextarea = document.getElementById('skills-textarea');
    
    const resumeFile = document.getElementById('resume-file');
    const dropZone = document.getElementById('drop-zone');
    const fileNameDisplay = document.getElementById('file-name-display');
    const fileStatusInfo = document.getElementById('file-status-info');
    const uploadResumeBtn = document.getElementById('upload-resume-btn');
    
    const mainSection = document.getElementById('main-section');
    const resultsSection = document.getElementById('results-section');
    const loadingSpinner = document.getElementById('loading-spinner');
    const startOverBtn = document.getElementById('start-over-btn');

    // --- State ---
    let currentAnalysisData = null;
    let skillChart = null;
    let selectedCareerIndex = 0;

    // --- Tabs Logic ---
    tabs.forEach(tab => {
        tab.addEventListener('click', () => {
            tabs.forEach(t => t.classList.remove('active'));
            tabContents.forEach(c => c.classList.remove('active'));
            
            tab.classList.add('active');
            document.getElementById(tab.dataset.target).classList.add('active');
        });
    });

    // --- File Upload Logic ---
    dropZone.addEventListener('click', () => resumeFile.click());
    
    dropZone.addEventListener('dragover', (e) => {
        e.preventDefault();
        dropZone.style.borderColor = 'var(--accent)';
        dropZone.style.background = 'rgba(88, 166, 255, 0.05)';
    });

    dropZone.addEventListener('dragleave', (e) => {
        e.preventDefault();
        dropZone.style.borderColor = 'var(--border-color)';
        dropZone.style.background = 'rgba(0, 0, 0, 0.1)';
    });

    dropZone.addEventListener('drop', (e) => {
        e.preventDefault();
        dropZone.style.borderColor = 'var(--border-color)';
        dropZone.style.background = 'rgba(0, 0, 0, 0.1)';
        
        if (e.dataTransfer.files.length > 0) {
            handleFileSelection(e.dataTransfer.files[0]);
        }
    });

    resumeFile.addEventListener('change', (e) => {
        if (e.target.files.length > 0) {
            handleFileSelection(e.target.files[0]);
        }
    });

    function handleFileSelection(file) {
        if (file.type !== 'application/pdf') {
            fileStatusInfo.textContent = 'Please select a valid PDF file.';
            fileStatusInfo.style.color = 'var(--warning)';
            uploadResumeBtn.disabled = true;
            return;
        }
        
        fileNameDisplay.textContent = file.name;
        fileStatusInfo.textContent = 'File selected successfully. Ready to scan.';
        fileStatusInfo.style.color = 'var(--success)';
        uploadResumeBtn.disabled = false;
    }

    // --- API Calls ---
    const API_BASE = 'http://localhost:8000/api';

    analyzeSkillsBtn.addEventListener('click', async () => {
        const skillsText = skillsTextarea.value.trim();
        if (!skillsText) return;

        const skills = skillsText.split(',').map(s => s.trim()).filter(s => s);
        
        showLoading();
        try {
            const res = await fetch(`${API_BASE}/analyze-skills`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ skills })
            });
            const data = await res.json();
            handleAnalysisResult(data);
        } catch (error) {
            console.error('API Error:', error);
            hideLoading();
            alert('Failed to analyze skills. Please ensure the backend is running.');
        }
    });

    uploadResumeBtn.addEventListener('click', async () => {
        const file = resumeFile.files[0];
        if (!file) return;

        const formData = new FormData();
        formData.append('file', file);

        showLoading();
        try {
            const res = await fetch(`${API_BASE}/upload-resume`, {
                method: 'POST',
                body: formData
            });
            const data = await res.json();
            handleAnalysisResult(data);
        } catch (error) {
            console.error('API Error:', error);
            hideLoading();
            alert('Failed to parse resume. Please ensure the backend is running.');
        }
    });

    startOverBtn.addEventListener('click', () => {
        resultsSection.style.display = 'none';
        mainSection.style.display = 'flex';
        skillsTextarea.value = '';
        currentAnalysisData = null;
    });

    // --- UI State Management ---
    function showLoading() {
        document.querySelector('.input-card').style.display = 'none';
        loadingSpinner.style.display = 'flex';
    }

    function hideLoading() {
        document.querySelector('.input-card').style.display = 'block';
        loadingSpinner.style.display = 'none';
    }

    // --- Rendering Results ---
    function handleAnalysisResult(data) {
        currentAnalysisData = data;
        hideLoading();
        
        mainSection.style.display = 'none';
        resultsSection.style.display = 'block';
        
        renderExtractedSkills(data.user_skills);
        renderCareersList(data.recommended_careers);
        
        // Auto-select the top career match
        if (data.recommended_careers.length > 0) {
            selectCareer(0);
        }
    }

    function renderExtractedSkills(skills) {
        const container = document.getElementById('extracted-skills-container');
        container.innerHTML = '';
        
        if (skills.length === 0) {
            container.innerHTML = '<p class="text-secondary">No specific tech skills detected.</p>';
            return;
        }

        skills.forEach(skill => {
            const span = document.createElement('span');
            span.className = 'tag';
            span.textContent = skill;
            container.appendChild(span);
        });
    }

    function renderCareersList(careers) {
        const container = document.getElementById('careers-list-container');
        container.innerHTML = '';

        careers.forEach((career, index) => {
            const card = document.createElement('div');
            card.className = `career-card ${index === 0 ? 'selected' : ''}`;
            card.dataset.index = index;
            
            card.innerHTML = `
                <div class="career-card-header">
                    <h4>${career.title}</h4>
                    <span class="match-badge">${career.match_score}% Match</span>
                </div>
                <p>${career.description}</p>
            `;
            
            card.addEventListener('click', () => {
                document.querySelectorAll('.career-card').forEach(c => c.classList.remove('selected'));
                card.classList.add('selected');
                selectCareer(index);
            });
            
            container.appendChild(card);
        });
    }

    function selectCareer(index) {
        if (!currentAnalysisData || !currentAnalysisData.recommended_careers[index]) return;
        
        selectedCareerIndex = index;
        const career = currentAnalysisData.recommended_careers[index];
        
        document.getElementById('detail-career-title').textContent = career.title;
        document.getElementById('detail-match-score').textContent = `${career.match_score}% Match`;
        document.getElementById('detail-career-desc').textContent = career.description;
        
        // Phase 2 & 3: Show stats panel
        document.getElementById('phase2-stats').style.display = 'grid';
        renderRadarChart(career.domain_scores);
        updateReadinessCircle(career.readiness_score);
        
        // Phase 3: Market Data
        renderMarketInsights(career.market_data);
        
        renderMissingSkills(career.missing_skills);
        
        // Phase 3: Certifications
        renderCertifications(career.certifications);
        
        renderRoadmap(career.roadmap);
        
        // Phase 3: Projects
        renderPortfolioProjects(career.portfolio_projects);
        
        renderInterviewQuestions(career.interview_questions);
        
        // Phase 3: Resume Verbs
        renderResumeVerbs(career.resume_verbs);
    }

    function renderMarketInsights(data) {
        const widget = document.getElementById('market-insights-widget');
        if (!data || Object.keys(data).length === 0) {
            widget.style.display = 'none';
            return;
        }
        widget.style.display = 'flex';
        document.getElementById('market-salary').textContent = data.salary || 'N/A';
        document.getElementById('market-demand').textContent = data.demand || 'N/A';
    }

    function renderCertifications(certs) {
        const section = document.getElementById('certifications-section');
        const container = document.getElementById('certs-container');
        container.innerHTML = '';
        
        if (!certs || certs.length === 0) {
            section.style.display = 'none';
            return;
        }
        section.style.display = 'block';
        
        certs.forEach(cert => {
            const card = document.createElement('div');
            card.className = 'cert-card';
            card.innerHTML = `
                <span class="cert-name">${cert.name}</span>
                <span class="cert-provider">${cert.provider}</span>
                <a href="${cert.url}" target="_blank" class="cert-link">View Cert <i class="fas fa-external-link-alt"></i></a>
            `;
            container.appendChild(card);
        });
    }

    function renderPortfolioProjects(projects) {
        const section = document.getElementById('projects-section');
        const container = document.getElementById('projects-container');
        container.innerHTML = '';

        if (!projects || projects.length === 0) {
            section.style.display = 'none';
            return;
        }
        section.style.display = 'block';

        projects.forEach(project => {
            const card = document.createElement('div');
            card.className = 'project-card';
            card.innerHTML = `
                <h5>${project.title}</h5>
                <p>${project.desc}</p>
                <button class="build-btn">Build This Project</button>
            `;
            container.appendChild(card);
        });
    }

    function renderResumeVerbs(verbs) {
        const section = document.getElementById('resume-spark-section');
        const container = document.getElementById('resume-verbs-container');
        container.innerHTML = '';

        if (!verbs || verbs.length === 0) {
            section.style.display = 'none';
            return;
        }
        section.style.display = 'block';

        verbs.forEach(verb => {
            const span = document.createElement('span');
            span.className = 'verb-tag';
            span.textContent = verb;
            container.appendChild(span);
        });
    }

    function renderRadarChart(domainScores) {
        const ctx = document.getElementById('skillRadarChart').getContext('2d');
        const labels = Object.keys(domainScores);
        const data = Object.values(domainScores);

        if (skillChart) {
            skillChart.destroy();
        }

        skillChart = new Chart(ctx, {
            type: 'radar',
            data: {
                labels: labels,
                datasets: [{
                    label: 'Skill Match %',
                    data: data,
                    backgroundColor: 'rgba(88, 166, 255, 0.2)',
                    borderColor: 'rgba(88, 166, 255, 0.8)',
                    pointBackgroundColor: 'rgba(88, 166, 255, 1)',
                    borderWidth: 2
                }]
            },
            options: {
                scales: {
                    r: {
                        angleLines: { color: 'rgba(255, 255, 255, 0.1)' },
                        grid: { color: 'rgba(255, 255, 255, 0.1)' },
                        pointLabels: { color: '#8b949e', font: { size: 10 } },
                        ticks: { display: false, max: 100, min: 0, stepSize: 20 }
                    }
                },
                plugins: {
                    legend: { display: false }
                },
                maintainAspectRatio: false
            }
        });
    }

    function updateReadinessCircle(score) {
        const circle = document.getElementById('readiness-progress');
        const text = document.getElementById('readiness-text');
        
        // dasharray is "percent, 100"
        circle.style.strokeDasharray = `${score}, 100`;
        text.textContent = `${Math.round(score)}%`;
        
        // Color based on readiness
        if (score < 40) circle.style.stroke = 'var(--warning)';
        else if (score < 70) circle.style.stroke = 'var(--accent)';
        else circle.style.stroke = 'var(--success)';
    }

    function renderInterviewQuestions(questions) {
        const section = document.getElementById('interview-section');
        const container = document.getElementById('interview-questions-container');
        
        if (!questions || questions.length === 0) {
            section.style.display = 'none';
            return;
        }
        
        section.style.display = 'block';
        container.innerHTML = '';
        
        questions.forEach(item => {
            const card = document.createElement('div');
            card.className = 'question-card';
            card.innerHTML = `
                <div class="question-text">
                    <span>${item.q}</span>
                    <i class="fas fa-chevron-down"></i>
                </div>
                <div class="answer-text">${item.a}</div>
            `;
            
            card.addEventListener('click', () => {
                const ans = card.querySelector('.answer-text');
                const icon = card.querySelector('i');
                const isOpen = ans.style.display === 'block';
                
                ans.style.display = isOpen ? 'none' : 'block';
                icon.className = isOpen ? 'fas fa-chevron-down' : 'fas fa-chevron-up';
            });
            
            container.appendChild(card);
        });
    }

    // --- PDF Export Logic ---
    document.getElementById('export-pdf-btn').addEventListener('click', async () => {
        const { jsPDF } = window.jspdf;
        const target = document.getElementById('career-details-panel');
        const btn = document.getElementById('export-pdf-btn');
        const careerTitle = currentAnalysisData.recommended_careers[selectedCareerIndex].title;
        
        btn.disabled = true;
        const originalBtnText = btn.innerHTML;
        btn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Generating PDF...';

        try {
            // 1. Prepare for high-quality capture
            const clone = target.cloneNode(true);
            
            // Remove interactive elements from clone
            clone.querySelectorAll('.export-btn, .fas.fa-chevron-down, .fas.fa-chevron-up').forEach(el => el.remove());

            // Add a real div for the timeline line since pseudo-elements can be flaky in capture
            const timeline = clone.querySelector('.timeline');
            if (timeline) {
                const line = document.createElement('div');
                line.style.cssText = 'position: absolute; left: 0; top: 0; bottom: 0; width: 2px; background: #30363d; z-index: 0;';
                timeline.prepend(line);
            }

            // Fix Radar Canvas
            const originalCanvas = target.querySelector('canvas');
            const clonedCanvasArea = clone.querySelector('.chart-container');
            if (originalCanvas && clonedCanvasArea) {
                clonedCanvasArea.innerHTML = ''; // clear any empty canvas clone
                const img = document.createElement('img');
                img.src = originalCanvas.toDataURL('image/png');
                img.style.maxWidth = '100%';
                img.style.maxHeight = '100%';
                clonedCanvasArea.appendChild(img);
            }

            // Style the clone body-relative for layout stability
            Object.assign(clone.style, {
                position: 'absolute',
                left: '-10000px',
                top: '0',
                width: '800px',
                height: 'auto',
                background: '#0d1117',
                padding: '40px',
                color: '#e6edf3',
                display: 'block',
                zIndex: '-9999'
            });

            // Force visibility on all elements (bypass animations)
            clone.querySelectorAll('*').forEach(el => {
                el.style.opacity = '1';
                el.style.animation = 'none';
                el.style.transition = 'none';
                el.style.transform = 'none';
                el.style.visibility = 'visible';
            });

            document.body.appendChild(clone);

            // 2. Capture
            const canvas = await html2canvas(clone, {
                backgroundColor: '#0d1117',
                scale: 2,
                useCORS: true,
                logging: false,
                onclone: (doc) => {
                    // Final safety check inside html2canvas clone context
                    const c = doc.body.querySelector('[style*="-10000px"]');
                    if (c) c.style.opacity = '1';
                }
            });

            document.body.removeChild(clone);

            // 3. Multi-page Paging Logic
            const imgData = canvas.toDataURL('image/png');
            const pdf = new jsPDF('p', 'pt', 'a4');
            
            const pageWidth = pdf.internal.pageSize.getWidth();
            const pageHeight = pdf.internal.pageSize.getHeight();
            const margin = 40;
            const contentWidth = pageWidth - (margin * 2);
            const contentHeight = (canvas.height * contentWidth) / canvas.width;
            const pageInnerHeight = pageHeight - (margin * 2);
            
            let heightLeft = contentHeight;
            let currentOffset = 0;
            let pageNum = 0;

            while (heightLeft > 0) {
                if (pageNum > 0) pdf.addPage();
                
                // Overlay image with offset. Content above margin and below (margin + pageInnerHeight) is visible
                pdf.addImage(imgData, 'PNG', margin, margin - currentOffset, contentWidth, contentHeight);
                
                heightLeft -= pageInnerHeight;
                currentOffset += pageInnerHeight;
                pageNum++;
            }

            pdf.save(`AI_Career_Roadmap_${careerTitle.replace(/\s+/g, '_')}.pdf`);

        } catch (err) {
            console.error('PDF Export Error:', err);
            alert('PDF Generation failed. Try again or check the console for details.');
        } finally {
            btn.disabled = false;
            btn.innerHTML = originalBtnText;
        }
    });

    function renderMissingSkills(skills) {
        const section = document.getElementById('skill-gap-section');
        const container = document.getElementById('missing-skills-container');
        
        if (!skills || skills.length === 0) {
            section.style.display = 'none';
            return;
        }
        
        section.style.display = 'block';
        container.innerHTML = '';
        
        skills.forEach(skill => {
            const span = document.createElement('span');
            span.className = 'tag missing';
            span.textContent = skill;
            container.appendChild(span);
        });
    }

    function renderRoadmap(roadmap) {
        const section = document.getElementById('roadmap-section');
        const container = document.getElementById('timeline-container');
        
        if (!roadmap || roadmap.length === 0) {
            section.style.display = 'none';
            return;
        }
        
        section.style.display = 'block';
        container.innerHTML = '';
        
        roadmap.forEach((phase, index) => {
            const div = document.createElement('div');
            div.className = 'timeline-phase';
            
            let stepsHTML = '';
            phase.steps.forEach(step => {
                const resourcesHTML = step.resources.map(r => {
                    let icon = 'fa-link';
                    if (r.type === 'book') icon = 'fa-book';
                    if (r.type === 'video') icon = 'fa-play-circle';
                    
                    return `
                        <a href="${r.url}" target="_blank" class="resource-link ${r.type}">
                            <i class="fas ${icon}"></i>
                            ${r.label}
                        </a>
                    `;
                }).join('');

                stepsHTML += `
                    <div class="step-card">
                        <h6>${step.title}</h6>
                        <p>${step.description}</p>
                        <div class="step-resources">${resourcesHTML}</div>
                    </div>
                `;
            });
            
            div.innerHTML = `
                <div class="phase-marker"></div>
                <div class="phase-header">
                    <h5>${phase.phase}</h5>
                    <span class="phase-duration"><i class="far fa-clock"></i> ${phase.duration}</span>
                </div>
                <div class="phase-content">
                    <p class="text-secondary" style="font-size: 0.9rem; margin-bottom: 1rem;">Focus: ${phase.focus}</p>
                    <div class="steps-grid">
                        ${stepsHTML}
                    </div>
                </div>
            `;
            
            // Add a small staggered animation delay to each phase
            div.style.animation = `fadeIn 0.5s ease forwards ${index * 0.15}s`;
            div.style.opacity = '0';
            
            container.appendChild(div);
        });
    }
});
