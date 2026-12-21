-- Pandoc Lua filter for the CSC Quick Reference (index.md).
--
-- The page lays itself out for the docs site with Material's grid:
--   <div class="grid" markdown>  <div markdown>…</div>  <div markdown>…</div>  </div>
-- For LaTeX/PDF output this filter turns that grid into a two-column
-- multicols environment, with a column break between the inner divs,
-- and appends the "Updated <date>" footer.

if not FORMAT:match('latex') then
  return {}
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
