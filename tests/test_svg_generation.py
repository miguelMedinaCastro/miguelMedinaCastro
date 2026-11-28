"""Tests for SVG generation (SVGBuilder + templates)."""

from xml.etree import ElementTree

import pytest

from generator.config import validate_config
from generator.svg_builder import SVGBuilder
from generator.templates import work_stack


class TestSVGBuilder:
    def test_init(self, svg_builder):
        assert svg_builder.config["username"] == "galaxy-dev"

    def test_render_galaxy_header_valid_svg(self, svg_builder):
        svg = svg_builder.render_galaxy_header()
        assert svg.strip().startswith("<svg")
        assert svg.strip().endswith("</svg>")

    def test_galaxy_header_contains_name(self, svg_builder):
        svg = svg_builder.render_galaxy_header()
        assert "Nyx Orion" in svg

    def test_galaxy_header_contains_animations(self, svg_builder):
        svg = svg_builder.render_galaxy_header()
        assert "animate" in svg

    def test_render_stats_card_valid_svg(self, svg_builder):
        svg = svg_builder.render_stats_card()
        assert svg.strip().startswith("<svg")
        assert svg.strip().endswith("</svg>")

    def test_stats_card_contains_formatted_values(self, svg_builder):
        svg = svg_builder.render_stats_card()
        assert "1.8k" in svg  # commits=1847
        assert "342" in svg   # stars
        assert "156" in svg   # prs

    def test_render_tech_stack_valid_svg(self, svg_builder):
        svg = svg_builder.render_tech_stack()
        assert svg.strip().startswith("<svg")
        assert svg.strip().endswith("</svg>")

    def test_tech_stack_contains_language_names(self, svg_builder):
        svg = svg_builder.render_tech_stack()
        assert "Python" in svg
        assert "TypeScript" in svg

    def test_render_projects_constellation_valid_svg(self, svg_builder):
        svg = svg_builder.render_projects_constellation()
        assert svg.strip().startswith("<svg")
        assert svg.strip().endswith("</svg>")

    def test_projects_constellation_contains_repo_names(self, svg_builder):
        svg = svg_builder.render_projects_constellation()
        assert "nebula-ui" in svg
        assert "stargate-api" in svg


class TestEdgeCases:
    def test_empty_projects(self, cfg, sample_stats, sample_languages):
        cfg["projects"] = []
        config = validate_config(cfg)
        builder = SVGBuilder(config, sample_stats, sample_languages)
        svg = builder.render_projects_constellation()
        assert svg.strip().startswith("<svg")
        assert svg.strip().endswith("</svg>")

    def test_empty_languages(self, cfg, sample_stats):
        config = validate_config(cfg)
        builder = SVGBuilder(config, sample_stats, {})
        svg = builder.render_tech_stack()
        assert svg.strip().startswith("<svg")
        assert svg.strip().endswith("</svg>")

    def test_zero_stats(self, cfg, sample_languages):
        config = validate_config(cfg)
        zero_stats = {"commits": 0, "stars": 0, "prs": 0, "issues": 0, "repos": 0}
        builder = SVGBuilder(config, zero_stats, sample_languages)
        svg = builder.render_stats_card()
        assert svg.strip().startswith("<svg")
        assert svg.strip().endswith("</svg>")

    @pytest.mark.parametrize("method", ["render_setup_orbit", "render_work_stack", "render_deep_space"])
    def test_arm_cards_are_valid_xml_and_list_items(self, svg_builder, method):
        svg = getattr(svg_builder, method)()
        ElementTree.fromstring(svg)
        index = ["render_setup_orbit", "render_work_stack", "render_deep_space"].index(method)
        for item in svg_builder.galaxy_arms[index]["items"]:
            assert item in svg

    def test_work_stack_groups_keep_ungrouped_items(self):
        arm = {"name": "Backend", "items": ["A", "B"], "groups": {"G": ["A", "Missing"]}}
        assert work_stack.group_items(arm) == [("G", ["A"]), ("Other", ["B"])]

    def test_galaxy_header_embeds_avatar(self, sample_config, sample_stats):
        uri = "data:image/png;base64,AAAA"
        builder = SVGBuilder(validate_config(sample_config), sample_stats, {}, uri)
        svg = builder.render_galaxy_header()
        ElementTree.fromstring(svg)
        assert f'href="{uri}"' in svg
