-- Pandoc Lua filter for the CSC Quick Reference (index.md).
--
-- The page lays itself out for the docs site with Material's grid:
--   <div class="grid" markdown>  <div markdown>…</div>  <div markdown>…</div>  </div>
-- For LaTeX/PDF output this filter turns that grid into a two-column
-- multicols environment, with a column break between the inner divs,
-- and appends the "Updated <date>" footer.
--
-- Links to other Docs CSC pages are relative Markdown links in the source,
-- such as [FAQ](../../faq/index.md). In the PDF they become absolute links
-- to SITE_URL, and the URL itself is shown as the link text.
--
-- Inline code (the commands) is set on a light background box with the
-- site's code colours, so that it stands apart from the text around it
-- as it does on the site.

if not FORMAT:match('latex') then
  return {}
end

local SITE_URL = 'https://docs.csc.fi/'

-- The source file's directory relative to docs/, e.g.
-- 'support/training-material/csc-quick-reference'.
local function source_dir()
  local input = PANDOC_STATE.input_files[1]
  local cwd = pandoc.system.get_working_directory()
  local path = pandoc.path.directory(pandoc.path.join({ cwd, input }))
  path = path:gsub('\\', '/')
  local dir = path:match('/docs/(.*)$') or (path:match('/docs$') and '')
  if dir == nil then
    error('pdf.lua: the source file must be under a docs/ directory')
  end
  return dir
end

-- Resolve a relative link to a Markdown file into a Docs CSC URL.
local function site_url(target, dir)
  local path, fragment = target:match('^([^#]*)(#?.*)$')
  local segments = {}
  for segment in dir:gmatch('[^/]+') do table.insert(segments, segment) end
  for segment in path:gmatch('[^/]+') do
    if segment == '..' then
      table.remove(segments)
    elseif segment ~= '.' then
      table.insert(segments, segment)
    end
  end
  local url = table.concat(segments, '/')
  url = url:gsub('index%.md$', ''):gsub('%.md$', '/')
  return SITE_URL .. url .. fragment
end

function Link(el)
  local target = el.target
  if target:match('^%a[%w+.-]*:') or target:match('^[/#]') or target == '' then
    return nil
  end
  local url = site_url(target, source_dir())
  return pandoc.Link({ pandoc.Str(url) }, url)
end

-- Colours of inline code on the site (--md-code-fg-color and
-- --md-code-bg-color in overrides/assets/stylesheets/extra.css).
local HEADER = [[
\usepackage{xcolor}
\definecolor{qrcodefg}{HTML}{003E48}
\definecolor{qrcodebg}{HTML}{F2F7F8}
\newcommand{\qrcode}[1]{{\setlength{\fboxsep}{1.5pt}\colorbox{qrcodebg}{\color{qrcodefg}\vphantom{Ag|}#1}}}
]]

function Meta(meta)
  local includes = meta['header-includes'] or pandoc.List{}
  if pandoc.utils.type(includes) ~= 'List' then
    includes = pandoc.List{ includes }
  end
  includes:insert(pandoc.MetaBlocks{ pandoc.RawBlock('latex', HEADER) })
  meta['header-includes'] = includes
  return meta
end

function Code(el)
  return {
    pandoc.RawInline('latex', '\\qrcode{'),
    el,
    pandoc.RawInline('latex', '}'),
  }
end

local function latex(tex)
  return pandoc.RawBlock('latex', tex)
end

function Div(el)
  if not el.classes:includes('grid') then
    return nil
  end
  local blocks = pandoc.List{ latex('\\begin{multicols}{2}') }
  local first = true
  for _, child in ipairs(el.content) do
    if child.t == 'Div' then
      if not first then
        blocks:insert(latex('\\columnbreak'))
      end
      blocks:extend(child.content)
      first = false
    else
      blocks:insert(child)
    end
  end
  blocks:insert(latex('\\end{multicols}'))
  return blocks
end

function Pandoc(doc)
  doc.blocks:insert(latex('\\textcolor{lightgray}{Updated \\today}'))
  return doc
end
