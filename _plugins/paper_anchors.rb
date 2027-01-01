# The reading list links to `#paper-<id>` on every page that uses a paper. The
# full card of a paper (_includes/paper.html) has that address. Where a page
# only cites the paper in a line of text, the first citation gets it.
Jekyll::Hooks.register :documents, :post_render do |doc|
  next unless doc.output&.include?('class="paper-cite"')

  seen = {}
  doc.output = doc.output.gsub(/<span class="paper-cite" data-paper="([^"]+)">/) do |tag|
    id = Regexp.last_match(1)
    next tag if seen[id] || doc.output.include?(%(id="paper-#{id}"))

    seen[id] = true
    tag.sub('<span ', %(<span id="paper-#{id}" ))
  end
end
