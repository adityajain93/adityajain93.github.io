"""Apply personal content to a pinned upstream as-folio checkout."""
from pathlib import Path
import json
import re
import shutil
import sys

root = Path(sys.argv[1]).resolve()
repo = Path(__file__).resolve().parents[1]

def write(path, content):
    target = root / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding="utf-8")

config = root / "src/config/site.ts"
s = config.read_text()
s = s.replace("Albert Einstein", "Aditya Jain")
s = s.replace("einstein@example.com", "adityajain93@gmail.com")
s = s.replace("A simple, clean, and responsive Astro template for academics. Powered by as-folio.", "Machine learning, AI safety and research.")
s = re.sub(r"subtitle: `.*?`,", "subtitle: 'AI Safety · Trust & Safety · Child Safety',", s, flags=re.S)
s = re.sub(r"moreInfo: `.*?`,", "moreInfo: '',", s, flags=re.S)
for key, value in {"github_username": "adityajain93", "linkedin_username": "adityajain93"}.items():
    s = s.replace(f"{key}: undefined as string | undefined", f"{key}: '{value}' as string | undefined")
s = s.replace("scholar_userid: 'qc6CJjYAAAAJ'", "scholar_userid: undefined as string | undefined")
s = s.replace("inspire_id: '1010907'", "inspire_id: undefined as string | undefined")
s = s.replace("'/assets/pdf/example_pdf.pdf'", "''")
s = re.sub(r"items: \[.*?\] as NavItem\[\],", """items: [
      { label: 'about', href: '/' },
      { label: 'research', href: '/publications/' },
      { label: 'projects', href: '/projects/' },
    ] as NavItem[],""", s, flags=re.S)
s = s.replace("default: 'system' as", "default: 'dark' as")
s = s.replace("dark: 'auto' as string", "dark: '#aac1da' as string")
s = s.replace("light: 'auto' as string", "light: '#315d8c' as string")
s = s.replace("position: 'sticky' as", "position: 'normal' as")
s = s.replace("limit: 5 as number | undefined", "limit: 4 as number | undefined")
s = s.replace("calendarId: 'test@gmail.com'", "calendarId: ''")
s = s.replace("name: 'as-folio',", "name: 'Writing',")
s = s.replace("A simple, clean, and responsive Astro template for academics.", "Technical essays and research notes.")
s = re.sub(r"displayTags: \[.*?\],", "displayTags: [] as string[],", s)
for feature in ["altmetric", "dimensions", "inspirehep", "thumbnails", "masonry", "viewTransitions", "scrollable"]:
    s = s.replace(f"{feature}: true", f"{feature}: false")
config.write_text(s)

# Retain the existing public portrait and domain, not the template identity.
shutil.copyfile(repo / "assets/img/prof_pic.jpg", root / "public/assets/img/prof_pic.jpg")
shutil.copyfile(repo / "CNAME", root / "public/CNAME")
for path in (root / "src/content").iterdir():
    if path.is_dir():
        for f in path.rglob("*"):
            if f.is_file() and f.suffix in {".md", ".mdx"}:
                f.unlink()

write("src/data/about.mdx", """I work at the intersection of machine learning, trust and safety, and AI safety research, with a particular focus on making AI systems safer for children and young people.

My work is guided by the belief that increasingly capable AI systems should be safe, trustworthy, and equitably accessible, with their benefits shared broadly across society.

My research interests include AI safety evaluation, longitudinal interaction safety, and responsible AI development.

I have worked on large-scale machine learning systems at Meta and Instagram, SparkCognition, and Ola (ride-sharing). I studied computational science at the University of Texas at Austin and engineering at IIT Roorkee. My latest professional history and current role can be found [here on LinkedIn](https://www.linkedin.com/in/adityajain93/).
""")
write("src/data/papers.bib", """@inproceedings{jain2026whenshould,
  title={When Should the {AI} Stop? From Response-Level Child Safety to Longitudinal Interaction Safety},
  author={Jain, Aditya},
  year={2026},
  booktitle={NeurIPS 2026 Workshop on Child Safety in AI},
  website={https://childsafety-ai.github.io/}
}

@misc{jain2020biased,
  title={Biased Models Have Biased Explanations},
  author={Jain, Aditya and Ravula, Manish and Ghosh, Joydeep},
  year={2020},
  arxiv={2012.10986},
  html={https://arxiv.org/abs/2012.10986},
  abbr={arXiv},
  selected={true}
}
""")
write("src/data/coauthors.yml", "{}\n")
write("src/data/citations.yml", "{}\n")
write("src/data/resume.json", json.dumps({"basics": {"name": "Aditya Jain", "url": "https://adityajain.in"}}))
write("src/data/repositories.yml", "github_users:\n  - adityajain93\ngithub_repos: []\nrepo_description_lines_max: 2\n")
write("src/data/cv.yml", "cv: {}\n")
write("src/content/announcements/2023-01-24.md", "---\ndate: 2023-01-24\n---\n\nWebsite launch.\n")
write("src/content/announcements/2023-01-31.md", "---\ndate: 2023-01-31\n---\n\nTechnically reviewed [Deep Learning and XAI Techniques for Anomaly Detection](https://www.amazon.com/dp/180461775X).\n")
colors = root / "src/styles/_colors.css"
with colors.open("a") as f:
    f.write("\nhtml[data-theme='dark'] { --global-bg-color: #0d0d0e; --global-card-bg-color: #171719; --global-text-color: #e9e9ed; --global-text-color-light: #a6a6ae; --global-divider-color: #303034; --global-footer-bg-color: #0d0d0e; --global-footer-text-color: #a6a6ae; --global-footer-link-color: #aac1da; }\n")
# Do not publish the bundled example CV.
(root / "public/assets/pdf/example_pdf.pdf").unlink(missing_ok=True)

# Curated rolling updates: only public, approved activity; never review contents.
for update in sorted((repo / "content/updates").glob("*.md")):
    if update.name == "README.md":
        continue
    shutil.copyfile(update, root / "src/content/announcements" / update.name)

homepage = root / "src/pages/index.astro"
h = homepage.read_text()
h = h.replace(">\n                news\n", ">\n                updates\n")
homepage.write_text(h)
# The existing news page serves as the full chronological archive.

# LinkedIn is the professional profile; remove the redundant CV route.
(root / "src/pages/cv.astro").unlink(missing_ok=True)

# Curated public project entries.
for project in sorted((repo / "content/projects").glob("*.md")):
    shutil.copyfile(project, root / "src/content/projects" / project.name)

# Curated published external writing, with links to original publishers.
for article in sorted((repo / "content/writing").glob("*.md")):
    shutil.copyfile(article, root / "src/content/posts" / article.name)

# Small, original schematic thumbnails; no unlicensed publisher artwork.
thumbs = root / "public/assets/img/thumbnails"
thumbs.mkdir(parents=True, exist_ok=True)
for thumb in (repo / "content/thumbnails").glob("*.svg"):
    shutil.copyfile(thumb, thumbs / thumb.name)

post_card = root / "src/components/blog/PostCard.astro"
post_card.write_text(post_card.read_text().replace('width="150"\n          height="120"', 'width="120"\n          height="96"\n          style="width: 120px; max-width: 100%; aspect-ratio: 5/4; object-fit: contain;"'))
project_card = root / "src/components/projects/ProjectCard.astro"
project_card.write_text(project_card.read_text().replace("height: 200px;", "height: 96px;").replace("object-fit: cover;", "object-fit: contain;").replace("width: 100%;\n    height: 96px;", "width: 120px;\n    max-width: 100%;\n    margin: 1rem 1.25rem 0;\n    height: 96px;"))

# Use the supplied portrait rather than the legacy profile picture.
shutil.copyfile(repo / "assets/img/headshot.webp", root / "public/assets/img/headshot.webp")
config.write_text(config.read_text().replace("avatar: '/assets/img/prof_pic.jpg'", "avatar: '/assets/img/headshot.webp'"))
profile = root / "src/components/about/ProfilePhoto.astro"
profile.write_text(profile.read_text().replace("'/assets/img/prof_pic.jpg'", "'/assets/img/headshot.webp'").replace('height="200"', 'height="250"'))

# Public research inventory, separate from private evidence.
shutil.copyfile(repo / "content/publications.bib", root / "src/data/papers.bib")
config.write_text(config.read_text().replace("scholar_userid: undefined as string | undefined", "scholar_userid: 'cyNFJpMAAAAJ' as string | undefined"))
# Remove search controls, retain publication rendering and links.
bib_component = root / "src/components/publications/BibSearch.tsx"
b = bib_component.read_text()
b, n = re.subn(r"  const \[query, setQuery\] = useState\(''\);.*?\}, \[entries, query\]\);", "  const filtered = entries;", b, count=1, flags=re.S)
assert n == 1, "Expected publication search state"
b, n = re.subn(r"      \{/\* Search bar \*/\}.*?(?=      \{/\* Publications grouped by year \*/\})", "", b, count=1, flags=re.S)
assert n == 1, "Expected publication search UI"
bib_component.write_text(b)
research = root / "src/pages/publications/index.astro"
h = research.read_text().replace('title="Publications"', 'title="Research"').replace('class="post-title">publications</h1>', 'class="post-title">Research</h1>')
h = h.replace('<article>\n      <BibSearch', '<article>\n      <h2>Publications</h2>\n      <p><a href="https://scholar.google.com/citations?user=cyNFJpMAAAAJ&amp;hl=en">Google Scholar profile</a></p>\n      <BibSearch')
h = h.replace('    </article>', '      <h2 class="mt-8">Reviews</h2>\n      <p>Academic service and completed peer reviews.</p>\n      <div class="research-reviews">{reviewEntries.map(({ item, rendered: { Content } }) => <div class="research-item"><time datetime={item.data.date.toISOString()}>{item.data.date.toISOString().slice(0,7)}</time><div><Content /></div></div>)}</div>\n    </article>')
h = h.replace("import yaml from 'js-yaml';", "import yaml from 'js-yaml';\nimport { getCollection, render } from 'astro:content';")
h = h.replace("const badges = site.publications.badges;", "const badges = site.publications.badges;\nconst reviewItems = (await getCollection('announcements')).filter(e => /-(facct|aaai-bridge|www|neurips-xai|emnlp-wnut|icir|ieee-tce|aies|amlds|naacl-wnut|iclr-xai|iclr-reason|iclr-sllm)$/.test(e.id)).sort((a,b) => b.data.date.getTime() - a.data.date.getTime());\nconst reviewEntries = await Promise.all(reviewItems.map(async item => ({item, rendered: await render(item)})));")
research.write_text(h)

# Bring published articles and speaking engagements into Research.
h = research.read_text()
h = h.replace("const reviewEntries = await Promise.all", """const articles = (await getCollection('posts')).filter(p => !p.data.draft && !p.data.hidden && p.data.redirect).sort((a,b) => b.data.date.getTime() - a.data.date.getTime());
const talkItems = (await getCollection('announcements')).filter(e => /-(ai4|octoai|dis|ai-user|datahour|kagglex|global-ai)$/.test(e.id)).sort((a,b) => b.data.date.getTime() - a.data.date.getTime());
const talks = await Promise.all(talkItems.map(async item => ({item, rendered: await render(item)})));
const reviewEntries = await Promise.all""")
h = h.replace('<h2 class="mt-8">Reviews</h2>', """<h2 class="mt-8">Technical articles</h2>
      <div class="research-articles">
        {articles.map(post => (
          <div class="research-item">
            {post.data.image && <img src={withBase(post.data.image)} alt="" width="96" height="77" loading="lazy" />}
            <div><a href={post.data.redirect} target="_blank" rel="noopener noreferrer"><strong>{post.data.title}</strong></a><p>{post.data.description} · {post.data.date.getUTCFullYear()}</p></div>
          </div>
        ))}
      </div>
      <h2 class="mt-8">Talks &amp; media</h2>
      <div class="research-talks">
        {talks.map(({item, rendered: {Content}}) => (
          <div class="research-item"><time datetime={item.data.date.toISOString()}>{item.data.date.toISOString().slice(0,7)}</time><div><Content /></div></div>
        ))}
      </div>
      <h2 class="mt-8">Reviews</h2>""")
h += """
<style>
  .research-item { display: flex; align-items: flex-start; gap: 1rem; padding: .75rem 0; border-bottom: 1px solid var(--global-divider-color); }
  .research-item img { flex: 0 0 96px; width: 96px; height: 77px; object-fit: contain; border-radius: 5px; }
  .research-item p { margin: .25rem 0; font-size: .875rem; color: var(--global-text-color-light); }
  .research-item time { flex: 0 0 4.5rem; font-size: .8rem; color: var(--global-text-color-light); }
  @media(max-width: 480px) { .research-item { gap: .75rem; } .research-item img { flex-basis: 64px; width:64px; height:52px; } }
</style>
"""
assert "Technical articles</h2>" in h and "Talks &amp; media</h2>" in h
research.write_text(h)

# Explicitly identify the conference speaking section.
research.write_text(research.read_text().replace("Talks &amp; media</h2>", "Invited Talks &amp; Panels</h2>"))

# Keep the personal-views disclaimer at the bottom of the homepage.
homepage_text = homepage.read_text()
assert homepage_text.count("</article>") == 1
homepage.write_text(homepage_text.replace("</article>", """<p style="margin-top: 2.5rem; padding-top: 1rem; border-top: 1px solid var(--global-divider-color); font-size: 0.8rem; color: var(--global-text-color-light); font-style: italic;">The views expressed on this website are my own and do not represent those of my employer.</p>
    </article>"""))

# Independent research interests, kept separate from formal publications.
h = research.read_text()
marker = "<h2>Publications</h2>"
assert h.count(marker) == 1
h = h.replace(marker, """<section aria-labelledby="research-interests">
        <h2 id="research-interests">Research Interests &amp; Explorations</h2>
        <p>I find the sociotechnical challenges surrounding increasingly capable AI systems particularly fascinating to explore. My interests broadly center on understanding and mitigating near-term harms, especially those that disproportionately affect marginalized and vulnerable populations.</p>
        <p>Below are a few research areas that I enjoy exploring in my own time, along with selected readings, independent research efforts, and evolving ideas.</p>
        <h3>Child Safety in AI</h3>
        <p>I am interested in how AI systems affect children and adolescents, particularly the developmental risks of sustained interactions, age-appropriate safeguards, and approaches to measuring and mitigating longitudinal harms.</p>
        <p><strong>Selected readings &amp; related work</strong></p>
        <ul><li>When Should the AI Stop? From Response-Level Child Safety to Longitudinal Interaction Safety — see publications below.</li></ul>
        <h3>AI Risk &amp; Safety Evaluation</h3>
        <p>I am interested in understanding real-world AI harms, identifying gaps in existing evaluation frameworks, and developing more reliable approaches to measuring and mitigating emerging risks.</p>
        <p><strong>Selected readings &amp; related work</strong></p>
        <ul><li><a href="https://arxiv.org/abs/2012.10986">Biased Models Have Biased Explanations</a></li></ul>
        <h3>Research Notebook</h3>
        <p>An informal collection of research ideas, observations, and open questions that I am interested in exploring further.</p>
        <p>I welcome conversations and potential collaborations on these and related topics.</p>
      </section>
      <h2 class="mt-8">Publications</h2>""", 1)
research.write_text(h)
