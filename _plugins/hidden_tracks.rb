# Tracks named under `hidden_tracks:` in _config.yml stay in the repository but
# are left out of the site: their pages are not built, so they are missing from
# the search and the sitemap too, and their entry in _data/navigation.yml is
# dropped, which takes them out of the track menu, the home page, the sidebar
# and the previous/next links. Take a name off the list to bring a track back.
Jekyll::Hooks.register :site, :post_read do |site|
  names = Array(site.config["hidden_tracks"])
  next if names.empty?

  hidden = names.map { |name| "/#{name}/" }
  %w[tracks glossary].each { |file| names.each { |name| site.data[file].delete(name) } }
  site.data["navigation"].reject! { |item| hidden.include?(item["url"]) }
  site.collections["docs"].docs.reject! { |doc| hidden.any? { |root| doc.url.start_with?(root) } }
end
