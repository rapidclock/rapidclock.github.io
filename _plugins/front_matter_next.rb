# Jekyll answers `page.next` on a collection document with the next document
# in the collection, which hides the `next:` list a page writes in its front
# matter (the "Where to go next" links). Copy that list to `next_pages`, which
# _layouts/doc.html reads instead.
Jekyll::Hooks.register :documents, :pre_render do |doc|
  links = doc.data["next"]
  links = [links] if links.is_a?(String) && !links.empty?
  doc.data["next_pages"] = links if links.is_a?(Array) && !links.empty?
end
