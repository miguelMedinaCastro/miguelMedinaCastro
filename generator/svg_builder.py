"""SVG Builder — orchestrator connecting config, stats, and templates."""

from generator.templates import (
    deep_space,
    galaxy_header,
    projects_constellation,
    setup_orbit,
    stats_card,
    tech_stack,
    work_stack,
)
from generator.utils import resolve_arm_colors


class SVGBuilder:
    """Builds all SVG assets from config and GitHub data.

    Expects a config dict that has already been through validate_config(),
    which resolves theme defaults and applies missing optional fields.
    """

    def __init__(self, config: dict, stats: dict, languages: dict, avatar: str = None):
        self.config = config
        self.stats = stats
        self.languages = languages
        self.avatar = avatar
        self.theme = config["theme"]
        self.galaxy_arms = config.get("galaxy_arms", [])
        self.projects = config.get("projects", [])

    def render_galaxy_header(self) -> str:
        return galaxy_header.render(
            config=self.config,
            theme=self.theme,
            galaxy_arms=self.galaxy_arms,
            projects=self.projects,
            avatar=self.avatar,
        )

    def render_stats_card(self) -> str:
        metrics = self.config["stats"]["metrics"]
        return stats_card.render(
            stats=self.stats,
            metrics=metrics,
            theme=self.theme,
        )

    def render_tech_stack(self) -> str:
        lang_config = self.config.get("languages", {})
        return tech_stack.render(
            languages=self.languages,
            theme=self.theme,
            exclude=lang_config.get("exclude", []),
            max_display=lang_config.get("max_display", 8),
        )

    def _render_arm_card(self, template, index: int) -> str:
        """Render a section card from the galaxy arm at `index` (empty if absent)."""
        colors = resolve_arm_colors(self.galaxy_arms, self.theme)
        if index < len(self.galaxy_arms):
            return template.render(self.galaxy_arms[index], colors[index], self.theme)
        return template.render({}, self.theme["synapse_cyan"], self.theme)

    def render_setup_orbit(self) -> str:
        return self._render_arm_card(setup_orbit, 0)

    def render_work_stack(self) -> str:
        return self._render_arm_card(work_stack, 1)

    def render_deep_space(self) -> str:
        return self._render_arm_card(deep_space, 2)

    def render_projects_constellation(self) -> str:
        return projects_constellation.render(
            projects=self.projects,
            galaxy_arms=self.galaxy_arms,
            theme=self.theme,
        )
