# The topic list and the list of a track's pages stand on every page. Jekyll
# would draw them again for each one, entry by entry, so the time for a build
# grew with the square of the number of pages. This keeps what was drawn:
#
#   nav-node.html          a branch of the topic list looks the same on every
#                          page outside that branch
#   track-pages-json.html  is the same on every page of a track
#
# It changes how long the build takes and nothing on the pages. The templates
# use the normal `include`, so the site also builds without this file.
class DrawOnce < Jekyll::Tags::IncludeTag
  @drawn = {}
  @inside = {}
  class << self
    attr_reader :drawn, :inside

    # The addresses in a branch, and those of its groups. A group is open when
    # the page's address contains its own (see nav-node.html).
    def branch(item)
      inside[item.object_id] ||= begin
        below = item["children"] || []
        parts = below.map { |child| branch(child) }
        [[item["url"], *parts.flat_map(&:first)],
         [*(item["url"] if below.any?), *parts.flat_map(&:last)]]
      end
    end
  end

  def render(context)
    key = key_for(context)
    return super unless key

    self.class.drawn[key] ||= super
  end

  private

  # What the result depends on, or nil to draw it anew.
  def key_for(context)
    case @file
    when "track-pages-json.html"
      [@file, parse_params(context)["track"]]
    when "nav-node.html"
      item, page, depth = parse_params(context).values_at("item", "current_url", "depth")
      addresses, groups = self.class.branch(item)
      [@file, item.object_id, depth] unless addresses.include?(page) || groups.any? { |url| page.to_s.include?(url) }
    end
  end
end

# `jekyll serve` builds again after a change: start afresh each time.
Jekyll::Hooks.register(:site, :pre_render) { [DrawOnce.drawn, DrawOnce.inside].each(&:clear) }
Liquid::Template.register_tag("include", DrawOnce)
