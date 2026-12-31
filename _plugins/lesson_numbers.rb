# Numbers for the lessons of a track, and links where a page names one.
#
# A track whose file in _data/tracks/ has a `numbering:` block counts its
# lessons by stage: the eleventh lesson of the fourteenth stage is 14.11. The
# order is that of _data/navigation.yml. Pages listed under `numbering.skip`
# (by the last part of their address) get no number.
#
# The number goes into the navigation entry (`number`, read by nav-node.html
# and section.html) and into the page (`lesson_number`, read by doc.html). In
# the text of the track, "lesson 14.11" becomes a link to that lesson, once in
# each paragraph, list item or cell. Text that already is a link, headings,
# code and pictures stay as they are.
#
# Without this file the site builds the same, without numbers and links.
module LessonNumbers
  SKIP = %w[a code pre script style svg summary button h1 h2 h3 h4 h5 h6].freeze
  BLOCK = %w[p li td th dd dt blockquote].freeze
  NAMED = /\b([Ll]essons?)(\s+)(\d{1,2}\.\d{1,2})(?![\d.]\d)((?:(?:,\s+(?:and\s+|or\s+)?|\s+(?:and|or|to)\s+)\d{1,2}\.\d{1,2}(?![\d.]\d))*)/

  class << self
    # root address of the track => { "14.11" => [address, title] }
    attr_reader :tracks

    def read(site)
      @tracks = {}
      docs = site.docs_to_write.to_h { |doc| [doc.url, doc] }
      (site.data["tracks"] || {}).each_value do |track|
        numbering = track["numbering"] or next
        root = site.data["navigation"].find { |item| item["url"] == track["root"] } or next
        @tracks[track["root"]] = count(root, Array(numbering["skip"]), docs)
      end
    end

    def count(root, skip, docs)
      found = {}
      stages = (root["children"] || []).select { |stage| stage["children"] }
      stages.each.with_index(1) do |stage, s|
        lessons = stage["children"].reject { |page| skip.include?(page["url"].split("/").last) }
        lessons.each.with_index(1) do |page, n|
          number = page["number"] = "#{s}.#{n}"
          found[number] = [page["url"], page["title"]]
          docs[page["url"]].data["lesson_number"] = number if docs[page["url"]]
        end
      end
      found
    end

    def link(html, lessons, own, baseurl)
      inside = 0
      named = {}
      html.gsub(/<!--.*?-->|<[^>]+>|[^<]+/m) do |part|
        if part.start_with?("<")
          tag = part[%r{\A</?([a-zA-Z0-9]+)}, 1].to_s.downcase
          named = {} if BLOCK.include?(tag)
          if SKIP.include?(tag) && !part.end_with?("/>")
            inside += part.start_with?("</") ? -1 : 1
          end
          part
        elsif inside.positive? || !part.include?("esson")
          part
        else
          part.gsub(NAMED) { words(Regexp.last_match, lessons, own, baseurl, named) }
        end
      end
    end

    # "lesson 14.11": the words are the link. "lessons 5.1 and 5.2": each number is one.
    def words(match, lessons, own, baseurl, named)
      word, space, first, rest = match.captures
      anchor = lambda do |number, text|
        address, title = lessons[number]
        next text if address.nil? || address == own || named[number]

        named[number] = true
        %(<a class="lesson-ref" href="#{baseurl}#{address}" title="#{CGI.escapeHTML(title)}">#{text}</a>)
      end
      return anchor.call(first, word + space + first) + rest unless word.end_with?("s")

      word + space + anchor.call(first, first) + rest.gsub(/\d{1,2}\.\d{1,2}/) { |number| anchor.call(number, number) }
    end
  end
end

Jekyll::Hooks.register(:site, :post_read) { |site| LessonNumbers.read(site) }

Jekyll::Hooks.register(:documents, :post_convert) do |doc|
  root, lessons = LessonNumbers.tracks.find { |address, _| doc.url.start_with?(address) }
  next unless root

  doc.content = LessonNumbers.link(doc.content, lessons, doc.url, doc.site.config["baseurl"].to_s)
end
