from pathlib import Path
from html import escape
import json, urllib.parse
D=Path('.')
pages=['Home','About','Research','Publications','Teaching','News','CV','Contact']
links={p:('index.html' if p=='Home' else p.lower()+'.html') for p in pages}
pubs=[
(2026,'PAIN','Transcranial direct current stimulation of primary motor cortex reduces thermal pain','Dehghani A, Gantz DM, Murphy EK, Nitsche MA, Halter RJ, Wager TD','Neuromodulation','10.1097/j.pain.0000000000003851','167(4), 880–892 · Online 2025'),
(2026,'Brain Sciences','Transcranial Alternating Current Stimulation for Pain: Mixed Evidence and the Path to Precision Neuromodulation','Fathi Y*, Dehghani A*, Gantz DM, Liberati G, Wager TD','Neuromodulation','10.3390/brainsci16020152','16(2), 152 · *Equal contribution'),
(2026,'Diagnostics','Transfer Learning and Optimized Machine Learning Techniques for Multiclass Diabetic Retinopathy Classification Using Retinal Images','Yousefi M-R, Bakrani A, Ebrahimzadeh E, Dehghani A','Machine learning','10.3390/diagnostics16142189','16(14), 2189'),
(2025,'PAIN','Independent effects of transcranial direct current stimulation and social influence on pain','Dehghani A, Bango CI, Murphy EK, Halter RJ, Wager TD','Pain & behavior','10.1097/j.pain.0000000000003338','166(1), 87–98 · Online 2024'),
(2025,'Cognitive Neurodynamics','Neuroenhancement by repetitive Transcranial Magnetic Stimulation (rTMS) on DLPFC in Healthy Adults','Ebrahimzadeh E, Sadjadi SM, Asgarinejad M, Dehghani A, Rajabion L, Soltanian-Zadeh H','Neuromodulation','10.1007/s11571-024-10195-w','19(1), 34'),
(2024,'Signal Processing and Renewable Energy','Using the Electrocardiogram Signal to Identify and Detection Heart Diseases by Combining Time and Frequency Characteristics','Yousefi M-R, Khanahmadi N, Dehghani A','Machine learning','','8(2), 1–22'),
(2024,'Journal of Integrative Neuroscience','Utilizing Phase Locking Value to Determine Neurofeedback Treatment Responsiveness in Attention Deficit Hyperactivity Disorder','Yousefi M-R, Khanahmadi N, Dehghani A','Neuroimaging','','23(6), 121'),
(2024,'Psychiatry Research: Neuroimaging','Non-linear Processing and Reinforcement Learning to Predict rTMS Treatment Response in Depression','Ebrahim-Zadeh E, Dehghani A, Asgarinejad M, Soltanian-Zadeh H','Neuromodulation','10.1016/j.pscychresns.2023.111764','337, 111764'),
(2023,'Frontiers in Human Neuroscience','Enhancing the Accuracy of Electroencephalogram-Based Emotion Recognition through Long Short-Term Memory Recurrent Deep Neural Networks','Yousefi M-R, Dehghani A, Taghaavifar H','Machine learning','','17'),
(2023,'Applied Sciences','Comparison of EEG based epilepsy diagnosis using neural networks and wavelet transform','Yousefi MR, Dehghani A, Golnejad S, Hosseini MM','Machine learning','','13(18), 10412'),
(2023,'NeuroImage','Neural modulation enhancement using connectivity-based EEG neurofeedback with simultaneous fMRI for emotion regulation','Dehghani A, Soltanian-Zadeh H, Hossein-Zadeh G-A','Neuroimaging','10.1016/j.neuroimage.2023.120320','279, 120320'),
(2023,'Frontiers in Human Neuroscience','Probing fMRI brain connectivity and activity changes during emotion regulation by EEG neurofeedback','Dehghani A, Soltanian-Zadeh H, Hossein-Zadeh G-A','Neuroimaging','','16'),
(2022,'Frontiers in Human Neuroscience','Dynamic functional connectivity estimation for neurofeedback emotion regulation paradigm with simultaneous EEG-fMRI analysis','Mosayebi R, Dehghani A, Hossein-Zadeh G-A','Neuroimaging','','16'),
(2021,'International Journal of Smart Electrical Engineering','Construction of Multi-Resolution Wavelet Based Mesh Free Method in Solving Poisson and Imaginary Helmholtz Problem','Yousefi MR, Dehghani A, Amini AA','Engineering','',''),
(2020,'Brain Connectivity','Global Data-Driven Analysis of Brain Connectivity during Emotion Regulation by EEG Neurofeedback','Dehghani A, Soltanian-Zadeh H, Hossein-Zadeh G-A','Neuroimaging','10.1089/brain.2019.0734','10(6), 302–315'),
(2013,'EURASIP Journal on Image and Video Processing','Human recognition based on retinal images and using new similarity function','Dehghani A, Ghassabi Z, Abrishami Moghaddam H, Moin MS','Engineering','10.1186/1687-5281-2013-58','2013, 58'),
(2012,'Biomedical Engineering Letters','Localization of the Optic Disc Center in Retinal Images based on the Harris Corner Detector','Dehghani A, Moin MS, Saghafi M','Engineering','10.1007/s13534-012-0072-9','2, 198–206'),
(2012,'International Journal of Computer Science and Information Security','New Verification Method Based on Rotation Invariant Moments','Dehghani A, Moradi A, Dehghani M','Engineering','','12(9), 102–106'),
(2012,'EURASIP Journal on Image and Video Processing','Optic disc localization in retinal images using histogram matching','Dehghani A, Abrishami Moghaddam H, Moin MS','Engineering','10.1186/1687-5281-2012-19','2012, 19')]
topics=[
('Precision neuromodulation','Developing individualized and functionally informed brain stimulation to engage distributed neural systems.','tDCS · tTIS · TMS · Electric-field modeling','How can stimulation be optimized for the anatomy and functional organization of each person?','I integrate biophysical modeling, neuroimaging, and behavioral experiments to understand stimulation effects and develop more precise targeting strategies.','field'),
('Brain networks & pain','Understanding how brain systems, expectations, and physiological processes shape pain and its modulation.','fMRI · Pain signatures · Psychophysiology','Which brain processes shape the experience of pain and its response to intervention?','I study experimental pain as a model for the interaction of sensory, affective, cognitive and autonomic processes. My work examines both stimulation-induced modulation and the effects of social context and expectation.','net'),
('Multimodal neurotechnology','Combining imaging, electrophysiology, and computational analysis to measure and modulate human brain function.','EEG–fMRI · Neurofeedback · Machine learning','How can complementary signals reveal the brain states that matter for intervention?','My doctoral work combined simultaneous EEG and fMRI to investigate connectivity-based neurofeedback for emotion regulation. I build on this foundation with computational biomarkers and physiology-informed approaches.','wave'),
('Decision-making & affect','Investigating how people make decisions involving pain, reward, and the experiences of others.','Behavioral modeling · Emotion · Social cognition','How do subjective experiences influence choices for oneself and others?','I use experimental tasks and computational models to study the influence of pain, reward, and social information on behavior, linking decisions to underlying neural processes.','choice')]
precision = topics[0]
topics[0] = (
    'Precision neuromodulation & tTIS',
    'Developing individualized brain stimulation, including temporal interference stimulation, to engage distributed neural systems.',
    precision[2],
    precision[3],
    'I integrate electric-field modeling, neuroimaging, and behavioral experiments to develop more precise stimulation strategies. My work includes transcranial temporal interference stimulation (tTIS), with a focus on frequency-dependent pain modulation and individualized targeting. A public preprint reports our randomized crossover study of motor cortex tTIS and experimental thermal pain.',
    precision[5],
)
tdcs_fmri = (
    'tDCS–fMRI and pain modulation',
    'Combining motor cortex stimulation, fMRI, pain ratings, and autonomic measures to investigate mechanisms of pain modulation.',
    'M1 stimulation · fMRI · Connectivity · Skin conductance · PPG',
    'How does motor cortex stimulation influence the brain systems and physiological processes involved in pain?',
    'My tDCS–fMRI research combines motor cortex stimulation with thermal pain testing, functional neuroimaging, and psychophysiology. I examine regional brain activity, functional connectivity, and multivariate pain signatures alongside behavioral ratings, skin conductance, and photoplethysmography (PPG). Integrating these measurements with individualized electric-field models helps investigate how stimulation exposure relates to brain responses and variation in pain modulation.',
    'tdcs-fmri',
)
pain_biomarkers = (
    'Pain biomarkers and individual differences',
    'Using multivariate brain signatures, including NPS and SIIPS, to study pain-related neural responses and variability in stimulation effects.',
    'Neurologic Pain Signature · SIIPS · Multivariate fMRI · Individual differences',
    'Can quantitative brain measures connect stimulation effects with individual differences in pain?',
    'I use established multivariate fMRI signatures, including the Neurologic Pain Signature (NPS) and the Stimulus Intensity Independent Pain Signature (SIIPS), to quantify pain-related brain responses. My analyses relate signature expression to reported pain, stimulation conditions, and autonomic responses. These measures provide complementary outcomes for investigating mechanisms of pain modulation and developing functionally informed, individualized stimulation strategies.',
    'pain-biomarkers',
)
topics = [topics[0], tdcs_fmri, pain_biomarkers, *topics[1:]]

email='Amin.Dehghani@dartmouth.edu'
scholar='https://scholar.google.com/citations?user=JxTcZpQAAAAJ&hl=en'
def button(label,href,kind='primary'):return f'<a class="btn {kind}" href="{href}">{label}</a>'
canlab_data = json.loads(Path('canlab-publications.json').read_text())['records']
canlab_by_doi = {record['doi']: record for record in canlab_data.values() if record.get('doi')}

def pub(p):
    year, journal, title, authors, category, doi, volume = p
    url = 'https://doi.org/' + doi if doi else 'https://scholar.google.com/scholar?q=' + urllib.parse.quote(title)
    record = canlab_by_doi.get(doi, {})
    status = record.get('status', 'published')
    article_label = "Article / DOI" if doi else "Find article"
    resource_links = [(article_label if status == "published" else "Preprint / DOI", url)]
    for link in record.get('links', []):
        if link.get('type') in ('pdf', 'code'):
            resource_links.append((link['label'].replace(' (GitHub)', ''), urllib.parse.urljoin('https://canlab.science/', link['url'])))
    if record:
        resource_links.append(('CANlab record', 'https://canlab.science/papers/' + record['id'] + '.html'))
    links_html = ''.join(f'<a href="{escape(href, quote=True)}" target="_blank" rel="noopener">{escape(label)}</a>' for label, href in resource_links)
    status_html = '<span class="preprint-label">Preprint · Not peer reviewed</span>' if status == 'preprint' else ''
    author_html = escape(authors).replace('Dehghani A', '<strong>Dehghani A</strong>').replace('Dehghani, A.', '<strong>Dehghani, A.</strong>')
    return f'<article class="publication" data-topic="{escape(category, quote=True)}" data-year="{year}" data-status="{status}" data-search="{escape(str(p).lower(), quote=True)}"><div class="pubmeta"><span>{escape(journal)}</span><span>{year}</span></div>{status_html}<h3><a href="{escape(url, quote=True)}" target="_blank" rel="noopener">{escape(title)}</a></h3><p class="authors">{author_html}</p><div class="pubbottom"><span>{escape(volume or category)}</span><div class="pub-links">{links_html}</div></div></article>'

preprints = []
for record in canlab_data.values():
    if record['status'] == 'preprint':
        authors = ', '.join(record['authors'])
        preprints.append((record['year'], record['journal'], record['title'], authors, 'Neuromodulation' if record['id'] == 'dehghanitemporal' else 'Neuroimaging', record['doi'], 'Public preprint'))

def head(kicker,title,desc):return f'<section class="pagehead"><div class="wrap"><p class="eyebrow">{kicker}</p><h1>{title}</h1><p class="intro">{desc}</p></div></section>'
def wrap(body):return '<section class="section"><div class="wrap">'+body+'</div></section>'
def topiccard(topic):
    title, description, methods, question, detail, anchor = topic
    return f'<a class="topic" href="research.html#{anchor}"><p class="topic-methods">{methods}</p><h3>{title}</h3><p>{description}</p><span class="topic-action">Explore this research</span></a>'

research_figures = json.loads(Path('research-figures.json').read_text())

def figure_slide(figure, index):
    image_path = 'assets/figures/' + figure['image']
    hidden = ' hidden' if index else ''
    loading = 'eager' if index == 0 else 'lazy'
    return f'<figure class="figure-slide" id="slide-{figure["id"]}" aria-label="{escape(figure["title"], quote=True)}"{hidden}><a class="slide-image" href="{image_path}" target="_blank" rel="noopener" aria-label="View full-size figure for {escape(figure["title"], quote=True)}"><img src="{image_path}" alt="{escape(figure["alt"], quote=True)}" loading="{loading}"></a><figcaption><p class="eyebrow">{figure["year"]} · {figure["area"]}</p><h2>{figure["title"]}</h2><p>{figure["caption"]}</p><p class="figure-citation">{figure["citation"]}</p><div class="figure-links"><a href="{figure["url"]}" target="_blank" rel="noopener">Read the paper</a><a href="{image_path}" target="_blank" rel="noopener">View full-size figure</a></div><p class="figure-rights">{figure["rights"]}</p></figcaption></figure>'

figure_selectors = ''.join(f'<button type="button" class="figure-selector" data-slide="{index}" aria-pressed="{str(index == 0).lower()}" aria-controls="slide-{figure["id"]}"><span>{figure["year"]}</span>{figure["label"]}</button>' for index, figure in enumerate(research_figures))
figure_gallery = '<section class="figure-showcase" aria-label="Research through the years" tabindex="0"><div class="gallery-heading"><h2>Research through the years</h2><div class="gallery-controls"><button type="button" id="previous-figure" aria-label="Previous research figure">Previous</button><button type="button" id="next-figure" aria-label="Next research figure">Next</button></div></div><div class="figure-selectors" aria-label="Choose a research figure">' + figure_selectors + '</div><div class="figure-slides">' + ''.join(figure_slide(figure, index) for index, figure in enumerate(research_figures)) + '</div><p id="figure-status" class="visually-hidden" role="status" aria-live="polite"></p></section>'

content = {}
content['Home'] = f'''<section class="hero"><div class="wrap"><div class="hero-overview"><div><p class="eyebrow">Dartmouth College</p><h1>Amin Dehghani<span>, Ph.D.</span></h1><p class="affiliation">Research Scientist · Psychological and Brain Sciences</p><p class="lab-affiliation"><a href="https://canlab.science/" target="_blank" rel="noopener">Cognitive and Affective Neuroscience Lab</a></p></div><div><h2>Precision neuromodulation.<br>Human brain mechanisms.</h2><p>I combine noninvasive brain stimulation, multimodal neuroimaging, and computational modeling to understand pain and develop individualized interventions.</p><div class="actions">{button('Explore research', 'research.html')}{button('View publications', 'publications.html', 'secondary')}</div></div></div>{figure_gallery}</div></section>'''
content['Home'] += wrap('<div class="sectiontitle"><div><p class="eyebrow">Research</p><h2>Connecting brain systems to intervention.</h2></div><a class="textlink" href="research.html">Research overview</a></div><div class="topics">' + ''.join(topiccard(topic) for topic in topics) + '</div>')
content['Home'] += wrap('<div class="sectiontitle"><div><p class="eyebrow">Selected publications</p><h2>Recent work and foundations.</h2></div><a class="textlink" href="publications.html">Browse publications</a></div><div class="pubgrid">' + ''.join(pub(pubs[index]) for index in [0, 3, 10]) + '</div>')
content['Home'] += wrap('<div class="feature"><div><p class="eyebrow">Research vision</p><h2>Toward individualized neurotechnology.</h2><p>My long-term goal is to unite quantitative biomarkers, individualized stimulation models, and adaptive neurotechnology. I use pain as a model system for studying distributed brain–body mechanisms and developing precise interventions.</p></div>' + button('About my work', 'about.html') + '</div>')
content['Home'] += wrap('<div class="sectiontitle"><div><p class="eyebrow">Open science</p><h2>Explore the work behind the papers.</h2></div></div><div class="resource-grid"><a class="resource" href="https://github.com/canlab/stimMAP_2025" target="_blank" rel="noopener"><h3>Motor cortex tDCS</h3><p>Public code accompanying the thermal pain study.</p><span>View study repository</span></a><a class="resource" href="https://github.com/canlab/stimMAP_2022_public" target="_blank" rel="noopener"><h3>Stimulation and social influence</h3><p>Public resources for the study of stimulation, expectation, and pain.</p><span>View study repository</span></a><a class="resource" href="https://canlab.science/resources.html" target="_blank" rel="noopener"><h3>CANlab tools and training</h3><p>Neuroimaging toolboxes, brain signatures, and learning resources from the lab.</p><span>Explore lab resources</span></a></div>')
content['About']=head('ABOUT','A scientist at the intersection of engineering and neuroscience.','I am a Research Scientist in the Department of Psychological and Brain Sciences at Dartmouth College.')+wrap('''<div class="split"><div><h2>My scientific journey</h2><p>My training spans electrical engineering, biomedical engineering, neuroimaging, computational modeling, and neuroscience. At Dartmouth, I investigate how noninvasive stimulation can modulate pain and how brain mechanisms can guide personalized interventions.</p><p>My doctoral research at the University of Tehran focused on connectivity-based neurofeedback using simultaneous EEG and fMRI for emotion regulation. During my postdoctoral training with Professor Tor D. Wager, I combined experimental pain research with neuroengineering approaches. At the <a href="https://canlab.science/" target="_blank" rel="noopener">Cognitive and Affective Neuroscience Lab (CANlab)</a>, these perspectives shape my long-term research vision: to measure, model and causally modulate distributed brain–body systems.</p><h2>Biomedical imaging foundations</h2><p>My earlier research developed retinal image analysis methods for optic disc localization and human recognition. This work in biomedical signal and image processing continues through machine learning applications, including retinal image classification for diabetic retinopathy.</p><h2>Research expertise</h2><div class="tags">'''+''.join(f'<span>{x}</span>' for x in ['Neural engineering','fMRI & EEG','Noninvasive brain stimulation','Electric-field modeling','Machine learning','Neurofeedback','Psychophysiology','Behavioral modeling'])+'''</div></div><aside class="panel"><h2>Academic appointments</h2><div class="timeline"><h3>Research Scientist</h3><p>2026–present · Dartmouth College</p><h3>Postdoctoral Research Fellow</h3><p>2021–2026 · Dartmouth College</p><h3>Ph.D. · Electrical / Biomedical Engineering</h3><p>2013–2020 · University of Tehran</p><h3>M.Sc. · Biomedical Engineering</h3><p>2008–2011 · K. N. Toosi University of Technology</p><h3>B.Sc. · Electrical Engineering</h3><p>2004–2008 · University of Tehran</p></div></aside></div>''')
def research_article(topic):
    title, description, methods, question, detail, anchor = topic
    figure_map = {
        'field': ('temporal-interference', ''),
        'tdcs-fmri': ('tdcs-pain', 'Related published motor cortex tDCS study (not the ongoing fMRI experiment).'),
        'net': ('tdcs-expectation', ''),
        'wave': ('eeg-fmri', ''),
    }
    illustration = ''
    if anchor in figure_map:
        figure_id, context = figure_map[anchor]
        figure = next(f for f in research_figures if f['id'] == figure_id)
        path = 'assets/figures/' + figure['image']
        context_html = f'<strong>{escape(context)}</strong><br>' if context else ''
        illustration = (
            f'<figure class="topic-figure"><a href="{path}" target="_blank" rel="noopener" aria-label="Enlarge study figure">'
            f'<img src="{path}" alt="{escape(figure["alt"], quote=True)}" loading="lazy"></a>'
            f'<figcaption>{context_html}{escape(figure["caption"])}'
            f'<p class="figure-citation"><a href="{figure["url"]}" target="_blank" rel="noopener">{escape(figure["citation"])}</a></p>'
            f'<p class="figure-rights">{escape(figure["rights"])}</p></figcaption></figure>'
        )
    focused = not illustration
    references = ''
    if anchor == 'field':
        references = '<p class="research-references"><a href="https://doi.org/10.64898/2026.04.15.718797" target="_blank" rel="noopener">Motor cortex tTIS study · Public preprint, not peer reviewed</a></p>'
    if anchor == 'pain-biomarkers':
        references = '<p class="research-references">Foundational signature papers · <a href="https://doi.org/10.1056/NEJMoa1204471" target="_blank" rel="noopener">NPS · Wager et al., 2013</a> · <a href="https://doi.org/10.1038/ncomms14211" target="_blank" rel="noopener">SIIPS · Woo et al., 2017</a></p>'
    class_name = 'research-detail research-focus' if focused else 'research-detail'
    return f'<article id="{anchor}" class="{class_name}">{illustration}<div><p class="eyebrow">{methods}</p><h2>{title}</h2><h3>{question}</h3><p>{detail}</p>{references}</div></article>'

content['Research']=head('RESEARCH','Understanding the brain. Engineering precision.','My research connects neural mechanisms, quantitative biomarkers, and personalized neurotechnology to advance human brain health.')+wrap(''.join(research_article(topic) for topic in topics))+wrap('''<h2>Future independent research directions</h2><div class="topics three"><article class="panel"><h3>Measure</h3><p>Develop multimodal imaging and physiological biomarkers of neural function and individual variability.</p></article><article class="panel"><h3>Model</h3><p>Build individualized computational models that unite anatomy, functional targets and stimulation parameters.</p></article><article class="panel"><h3>Modulate</h3><p>Develop adaptive, biomarker-guided neurotechnologies that respond to evolving neural and physiological states.</p></article></div><p class="note">My independent research vision connects these directions through multimodal measurement and personalized intervention.</p>''')
publication_years = sorted({p[0] for p in pubs + preprints}, reverse=True)
publication_areas = sorted({p[4] for p in pubs + preprints})
filters = '<div class="filter"><label for="search">Search publications<input id="search" type="search" placeholder="Title, author, journal, or keyword"></label><label for="topic">Research area<select id="topic"><option value="">All research areas</option>' + ''.join(f'<option>{area}</option>' for area in publication_areas) + '</select></label><label for="year">Year<select id="year"><option value="">All years</option>' + ''.join(f'<option>{year}</option>' for year in publication_years) + '</select></label><button class="btn secondary" id="reset-filters" type="button">Clear filters</button></div>'
content['Publications'] = head('Publications', 'Papers, preprints, and research resources.', 'Browse research across neuroscience, neuromodulation, and biomedical engineering. Search by topic or year and follow links to articles, PDFs, and available code.')
content['Publications'] += wrap(filters + '<div class="publication-tools"><p id="count" role="status" aria-live="polite"></p><a class="textlink" href="assets/Amin-Dehghani-Publications.bib" download>Download citations (BibTeX)</a></div><section class="publication-group" aria-labelledby="published-heading"><h2 id="published-heading">Peer-reviewed journal articles</h2><div class="publication-list">' + ''.join(pub(p) for p in pubs) + '</div></section><section class="publication-group" aria-labelledby="preprints-heading"><h2 id="preprints-heading">Public preprints</h2><p class="note">These manuscripts are publicly available and have not been peer reviewed.</p><div class="publication-list">' + ''.join(pub(p) for p in preprints) + '</div></section><div id="empty" class="empty-results" hidden>No matching publications. Try a different search or clear the filters.</div><section class="publication-group book-chapter"><h2>Book chapter</h2><article class="publication"><div class="pubmeta"><span>CRC Press</span><span>2014</span></div><h3>Review of Human Recognition Based on Retinal Images</h3><p>Dehghani A, Farzin H, Vahedian H, Nazari P, Dehghani M. In <em>Advances in Biometrics for Secure Human Authentication and Recognition.</em></p></article></section><p class="note">Selected PDF and code links and public preprint records are sourced from <a href="https://canlab.science/publications.html" target="_blank" rel="noopener">CANlab’s publication database</a>. Journal issue years are used for published articles, with online publication years noted where applicable.</p>')

# Export the same bibliography the visitor can browse.
bibtex = []
for index, publication in enumerate(pubs + preprints):
    year, journal, title, authors, category, doi, volume = publication
    record = canlab_by_doi.get(doi, {})
    author_field = ' and '.join(record.get('authors', authors.split(', ')))
    fields = {'title': '{' + title + '}', 'author': author_field, 'journal': journal, 'year': str(year)}
    if doi:
        fields['doi'] = doi
    if record.get('status') == 'preprint':
        fields['note'] = 'Preprint; not peer reviewed'
    bibtex.append('@article{dehghani' + str(year) + '_' + str(index + 1) + ',\n' + ',\n'.join('  ' + key + ' = {' + value + '}' for key, value in fields.items()) + '\n}')
(D / 'assets/Amin-Dehghani-Publications.bib').write_text('\n\n'.join(bibtex) + '\n')
content['Teaching']=head('TEACHING & MENTORSHIP','Learning through discovery and design.','I believe technical rigor, curiosity, and inclusive mentorship can help students become independent thinkers and creative problem solvers.')+wrap('''<div class="split"><div><h2>Teaching philosophy</h2><p>I connect engineering theory with practical biomedical questions through hands-on exercises, real datasets, and collaborative problem solving. My approach emphasizes active learning, reproducibility, and thoughtful use of AI tools.</p><h2>Teaching experience</h2><div class="timeline"><h3>Radiology Systems</h3><p>Teaching Assistant · University of Tehran · 2017–2018</p><h3>Biomedical Signal Processing</h3><p>Teaching Assistant · K. N. Toosi University of Technology · 2010–2011</p></div><h2>Workshops</h2><ul><li>Temporal interference stimulation · 2026</li><li>Transcranial direct current stimulation · 2024</li><li>EEG–fMRI data analysis · 2022</li><li>fMRI data analysis · 2019</li></ul></div><aside class="panel"><h2>Teaching interests</h2><ul><li>Biomedical signal and image processing</li><li>Medical imaging and bioinstrumentation</li><li>Research methods and statistics</li><li>Computational modeling</li><li>Neural engineering and neurotechnology</li><li>Machine learning for biomedical applications</li></ul><h2>Mentorship</h2><p>Supporting trainees in experimental design, analysis, scientific writing, and professional development, while building independence and confidence.</p></aside></div>''')
news=[('2026','Invited talk · TI-Solutions','Transcranial Electrical Stimulation for Pain: Initial Trials on Evoked Pain and Evidence from fMRI','June 2026'),('2026','NYC Neuromodulation Conference','Neural and Behavioral Effects of Transcranial Direct Current Stimulation (tDCS) on Thermal Pain Perception','New York, USA'),('2026','International Neuromodulation Society','Modulation of Pain Perception Through Frequency-Specific Temporal Interference Stimulation of the Motor Cortex','17th World Congress · Lisbon, Portugal'),('2025','US Association for the Study of Pain','Pain, Altruism, and Decision-Making: The Influence of Social Context and Task Repetition on Behavior and Placebo Effects','Chicago, USA'),('2025','International Brain Stimulation Conference','The Impact of Transcranial Direct Current Stimulation (tDCS) on Thermal Pain Perception: A Randomized Crossover Study','Kobe, Japan'),('2024','International Association for the Study of Pain','Transcranial Direct Current Stimulation (tDCS) and Social Manipulation Effects on Pain Relief','Amsterdam, Netherlands')]
content['News']=head('NEWS & TALKS','Research in the scientific community','Selected conference presentations and invited talks.')+wrap(''.join(f'<article class="news"><div class="year">{y}</div><div><p class="eyebrow">{j}</p><h3>{t}</h3><p>{v}</p></div></article>' for y,j,t,v in news))
research_archive = ''.join(f'<article class="figure-archive-card"><a class="archive-image" href="assets/figures/{figure["image"]}" target="_blank" rel="noopener"><img src="assets/figures/{figure["image"]}" alt="{escape(figure["alt"], quote=True)}" loading="lazy"></a><div><p class="eyebrow">{figure["year"]} · {figure["area"]}</p><h3>{figure["title"]}</h3><p>{figure["caption"]}</p><p class="figure-citation">{figure["citation"]}</p><p class="figure-rights">{figure["rights"]}</p><a href="{figure["url"]}" target="_blank" rel="noopener">Read the paper</a></div></article>' for figure in research_figures)
content['Research'] += wrap('<div class="sectiontitle"><div><p class="eyebrow">Research through the years</p><h2>From retinal imaging to precision neuromodulation.</h2></div></div><div class="figure-archive">' + research_archive + '</div>')
content['Research'] += wrap('<div class="sectiontitle"><div><p class="eyebrow">Tools and resources</p><h2>Methods shared by the lab.</h2></div></div><div class="resource-grid"><a class="resource" href="https://github.com/canlab/CanlabCore" target="_blank" rel="noopener"><h3>CANlab Core Tools</h3><p>MATLAB tools for neuroimaging analysis and multivariate prediction.</p><span>Browse the toolbox</span></a><a class="resource" href="https://github.com/canlab/Neuroimaging_Pattern_Masks" target="_blank" rel="noopener"><h3>Brain signatures and atlases</h3><p>Published signature patterns, atlases, and meta-analysis masks maintained by CANlab.</p><span>Explore patterns and atlases</span></a><a class="resource" href="https://canlab.science/research.html" target="_blank" rel="noopener"><h3>CANlab research</h3><p>The broader lab’s work on pain, affect, expectations, and brain–body interactions.</p><span>Visit CANlab research</span></a></div>')
content['CV']=head('CURRICULUM VITAE','Academic experience at a glance','A research-focused CV summary based on the December 18, 2026 curriculum vitae.')+wrap('''<div class="actions"><a href="assets/Amin-Dehghani-Academic-CV.pdf" class="btn primary" download>Download research CV (PDF)</a><button class="btn secondary" onclick="window.print()">Print this page</button></div><div class="split spaced"><div><h2>Research experience</h2><h3>Research Scientist, Dartmouth College</h3><p>2026–present · Precision neuromodulation, computational modeling and neuroimaging.</p><h3>Postdoctoral Research Fellow, Dartmouth College</h3><p>2021–2026 · Mentor: Tor D. Wager, Ph.D.</p><h2>Education</h2><ul><li>Ph.D., Electrical Engineering – Biomedical Engineering, University of Tehran, 2020</li><li>M.Sc., Biomedical Engineering, K. N. Toosi University of Technology, 2011</li><li>B.Sc., Electrical Engineering, University of Tehran, 2008</li></ul><h2>Funded research</h2><p>Co-PI, Innovations Accelerator for Cancer, Dartmouth College (2025). Personalized Transcranial Direct Current Stimulation for Cancer Pain.</p><p>Co-PI, Neukom Institute for Computational Science, Dartmouth College (2025). Development of Temporal Interference Stimulation for Cognitive Neuroscience Applications.</p></div><aside class="panel"><h2>Service & leadership</h2><p>Research project leadership and junior researcher mentorship at Dartmouth, 2021–2026.</p><p>Dartmouth Postdoc Association leadership team, 2022–2025.</p><h2>Technical expertise</h2><p>MATLAB, Python, SPM, FSL, CONN, EEGLAB, GIFT, biomedical signal processing and computational modeling.</p><h2>Scholarship</h2>'''+button('Browse publications','publications.html')+'''</aside></div><p class="note">The downloadable CV is a public-facing research CV summary; confidential grant applications and unpublished manuscripts are omitted.</p>''')
content['Contact']=head('CONTACT','Let’s connect.','I welcome conversations about research collaboration, neuroengineering, neuroscience, and mentorship.')+wrap(f'''<div class="split"><div class="panel"><h2>Email</h2><a class="email" href="mailto:{email}">{email}</a><div class="actions">{button('Send email','mailto:'+email)}<button class="btn secondary" id="copy">Copy email</button></div><p id="copy-status" role="status"></p><h2>Affiliation</h2><p>Department of Psychological and Brain Sciences<br>Dartmouth College<br>Moore Hall · Hanover, NH, USA</p></div><aside class="panel"><h2>Academic profiles</h2><p><a href="{scholar}" target="_blank" rel="noopener">Google Scholar</a></p><p><a href="https://canlab.science/people.html" target="_blank" rel="noopener">CANlab people</a></p><p><a href="https://orcid.org/0000-0002-1936-5574" target="_blank" rel="noopener">ORCID · 0000-0002-1936-5574</a></p><p><a href="https://www.linkedin.com/in/amin-dehghani-b4050b61/" target="_blank" rel="noopener">LinkedIn</a></p><p><a href="https://pubmed.ncbi.nlm.nih.gov/?term=Dehghani+A%5BAuthor%5D+Dartmouth" target="_blank" rel="noopener">PubMed</a></p></aside></div>''')
for page in pages:
 nav=''.join(f'<a href="{links[p]}" {"aria-current=page" if p==page else ""}>{p}</a>' for p in pages)
 html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="index,follow"><meta name="description" content="Amin Dehghani, Ph.D. — research in precision neuromodulation, neural engineering and computational neuroscience."><title>{page} | Amin Dehghani, Ph.D.</title><link rel="stylesheet" href="assets/style.css"><script src="assets/site.js" defer></script></head><body><a class="skip" href="#main">Skip to content</a><header><div class="wrap nav"><a class="brand" href="index.html"><span class="mark">AD</span><span>Amin Dehghani<small>Research Scientist</small></span></a><button id="menu" class="menu" aria-expanded="false" aria-controls="navigation">Menu</button><nav id="navigation" aria-label="Main navigation">{nav}</nav></div></header><main id="main">{content[page]}</main><footer><div class="wrap footer"><div><strong>Amin Dehghani, Ph.D.</strong><p>Neural Engineering · Computational Neuroscience</p><p>© 2026 Amin Dehghani</p></div><div><a href="mailto:{email}">{email}</a><br><a href="contact.html">Contact</a> · <a href="cv.html">CV</a> · <a href="https://canlab.science/" target="_blank" rel="noopener">CANlab</a></div></div></footer></body></html>'''
 (D/links[page]).write_text(html)
# sanitized public-facing CV summary
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet,ParagraphStyle
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer
from reportlab.lib.enums import TA_LEFT
styles=getSampleStyleSheet();styles.add(ParagraphStyle(name='CVBody',fontName='Helvetica',fontSize=9.6,leading=13,spaceAfter=5,textColor=colors.HexColor('#203343')));styles['Heading2'].textColor=colors.HexColor('#087f83')
story=[Paragraph('Amin Dehghani, Ph.D.',styles['Title']),Paragraph('Research Scientist | Dartmouth College | '+email,styles['CVBody']),Paragraph('Research-focused curriculum vitae · December 2026',styles['CVBody'])]
def section(title,items):
 story.append(Paragraph(title,styles['Heading2']))
 for item in items:story.append(Paragraph(escape(item),styles['CVBody']))
section('Appointments',['Research Scientist, Psychological and Brain Sciences, Dartmouth College (2026–present)','Postdoctoral Research Fellow, Dartmouth College (2021–2026); mentor: Tor D. Wager'])
section('Education',['Ph.D., Electrical Engineering – Biomedical Engineering, University of Tehran (2020)','M.Sc., Biomedical Engineering, K. N. Toosi University of Technology (2011)','B.Sc., Electrical Engineering, University of Tehran (2008)'])
section('Research interests',[x[0]+': '+x[2] for x in topics])
section('Funded research',['Co-PI, Innovations Accelerator for Cancer, Dartmouth College (2025), personalized tDCS for cancer pain','Co-PI, Neukom Institute for Computational Science, Dartmouth College (2025), temporal interference stimulation for cognitive neuroscience'])
section('Published journal articles',[f'{a}. {t}. {j}, {y}. {v}. '+(f'DOI: {doi}' if doi else '') for y,j,t,a,c,doi,v in pubs])
section('Book chapter',['Dehghani A, Farzin H, Vahedian H, Nazari P, Dehghani M. Review of Human Recognition Based on Retinal Images. CRC Press, 2014.'])
section('Teaching and mentorship',['Teaching Assistant, Radiology Systems, University of Tehran (2017–2018)','Teaching Assistant, Biomedical Signal Processing, K. N. Toosi University of Technology (2010–2011)','Workshop leadership: fMRI (2019), EEG–fMRI (2022), tDCS (2024), tTIS (2026)','Research mentorship and project leadership, Dartmouth College (2021–2026)'])
section('Selected presentations',[f'{y}: {t}. {j}, {v}.' for y,j,t,v in news])
section('Service and methods',['Dartmouth Postdoc Association leadership team (2022–2025)','Journal reviewing: NeuroImage, Frontiers in Human Neuroscience, Experimental Brain Research, and other journals','MATLAB, Python, FSL, SPM, CONN, EEGLAB, GIFT, computational modeling, biomedical signal and image processing'])
SimpleDocTemplate(str(D/'assets/Amin-Dehghani-Academic-CV.pdf'),rightMargin=46,leftMargin=46,topMargin=42,bottomMargin=42).build(story)
