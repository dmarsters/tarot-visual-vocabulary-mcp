"""
Tarot Visual Vocabulary MCP Server - Phase 2.7 + Forced Orbit Enhanced
======================================================================

Maps the 78-card tarot deck to visual aesthetic parameters using a 5D
coordinate system grounded in centuries of established visual grammar.

Architecture:
  Layer 1: Pure taxonomy (78 cards + 34 visual types) - 0 tokens
  Layer 2: Deterministic operations + trajectory dynamics + rhythmic
           composition + attractor visualization prompts - 0 tokens
  Layer 3: Claude synthesis - ~100-200 tokens

5D Parameter Space:
  symbolic_density    (0.0-1.0): Symbolic element count per composition
  arcana_weight       (0.0-1.0): Major (archetypal/mythic) ↔ Minor (narrative/scene)
  esoteric_layer      (0.0-1.0): Hidden symbolic overlay (Kabbalistic/astrological)
  temporal_register   (0.0-1.0): Art-historical period governing visual treatment
  chromatic_intention (0.0-1.0): Color as symbolic system vs decorative

Card Lookup:
  All 78 cards indexed by name, number, and suit.
  Direct coordinate retrieval with compositional geometry specs.

Forced Orbit Integration:
  Compatible with aesthetic-dynamics-core v1.0.0+
  Supports multi-domain compositional limit cycles
"""

import json
import math
from fastmcp import FastMCP

mcp = FastMCP("tarot-visual-vocabulary")

SERVER_VERSION = "1.0.0-phase2.7-attractor-viz"
VALIDATION_DATE = "2026-02-23"

# ============================================================================
# 5D Parameter Space Definition
# ============================================================================

TAROT_PARAMETER_NAMES = [
    "symbolic_density",
    "arcana_weight",
    "esoteric_layer",
    "temporal_register",
    "chromatic_intention",
]
TAROT_DIMENSIONALITY = 5
PARAMETER_BOUNDS = [0.0, 1.0]

# ============================================================================
# Deck Tradition Variants
# ============================================================================

DECK_TRADITIONS = {
    "marseille": {
        "description": "Tarot de Marseille — flat iconographic woodcut style, pip-based minor arcana",
        "temporal_register_bias": 0.0,
        "esoteric_layer_bias": 0.15,
        "chromatic_intention_bias": 0.2,
    },
    "rider_waite_smith": {
        "description": "Rider-Waite-Smith — narrative illustrated scenes, elemental color mapping",
        "temporal_register_bias": 0.3,
        "esoteric_layer_bias": 0.45,
        "chromatic_intention_bias": 0.5,
    },
    "thoth": {
        "description": "Aleister Crowley / Frieda Harris Thoth deck — geometric, Kabbalistic, planetary",
        "temporal_register_bias": 0.55,
        "esoteric_layer_bias": 0.95,
        "chromatic_intention_bias": 0.8,
    },
    "contemporary": {
        "description": "Modern reinterpretation — abstract, inclusive, deconstructed symbolism",
        "temporal_register_bias": 1.0,
        "esoteric_layer_bias": 0.3,
        "chromatic_intention_bias": 0.9,
    },
}

# ============================================================================
# 34 Visual Types (Compositional Archetypes)
# ============================================================================

TAROT_VISUAL_TYPES = {
    # --- Threshold Compositions ---
    "liminal_precipice": {
        "center": {
            "symbolic_density": 0.55, "arcana_weight": 0.95,
            "esoteric_layer": 0.4, "temporal_register": 0.3,
            "chromatic_intention": 0.5,
        },
        "keywords": [
            "figure at cliff edge, one foot suspended over void",
            "diagonal energy line from upper-left to lower-right drop",
            "small companion animal at figure's heel creating secondary focal point",
            "horizon line at 60% frame height, vast sky above",
            "bundle on staff creating asymmetric counterweight to falling vector",
        ],
        "optical": {"finish": "matte_parchment", "scatter": "diffuse_daylight", "transparency": "opaque_ground"},
        "color_associations": ["sky cerulean", "cliff ochre", "garment motley", "void deep blue", "sun gold"],
    },
    "catastrophic_rupture": {
        "center": {
            "symbolic_density": 0.85, "arcana_weight": 1.0,
            "esoteric_layer": 0.6, "temporal_register": 0.3,
            "chromatic_intention": 0.7,
        },
        "keywords": [
            "dominant vertical structure bisected by diagonal lightning at 30° angle",
            "two figures in freefall at mirrored 45° vectors left and right of center",
            "crown displaced from tower apex, tumbling at 15° rotation",
            "22 flame shapes (Yod letterforms) distributed across background field",
            "dark storm mass occupying upper 25% of frame",
        ],
        "optical": {"finish": "flash_illumination", "scatter": "lightning_specular", "transparency": "smoke_translucent"},
        "color_associations": ["flame orange", "storm charcoal", "lightning white", "stone grey", "night indigo"],
    },
    "metamorphic_transition": {
        "center": {
            "symbolic_density": 0.7, "arcana_weight": 0.95,
            "esoteric_layer": 0.55, "temporal_register": 0.3,
            "chromatic_intention": 0.45,
        },
        "keywords": [
            "skeletal rider on pale horse, moving left-to-right across frame",
            "figures in progressive states: fallen king, praying bishop, standing maiden, child offering flower",
            "sun rising between twin towers on horizon at exact frame center",
            "black banner with white rose creating high-contrast focal point",
            "ground transitioning from barren left to verdant right",
        ],
        "optical": {"finish": "twilight_matte", "scatter": "dawn_gradient", "transparency": "atmospheric_haze"},
        "color_associations": ["bone white", "banner black", "dawn gold", "earth umber", "rose white-pink"],
    },

    # --- Sovereignty Compositions ---
    "enthroned_authority": {
        "center": {
            "symbolic_density": 0.75, "arcana_weight": 0.9,
            "esoteric_layer": 0.5, "temporal_register": 0.3,
            "chromatic_intention": 0.55,
        },
        "keywords": [
            "central figure in bilateral symmetry, seated on architectural throne",
            "throne arms carved as ram heads at shoulder height flanking figure",
            "ankh scepter in right hand, orb in left creating horizontal balance",
            "mountain range backdrop establishing authority scale",
            "red robe filling lower 60% of frame as dominant color mass",
        ],
        "optical": {"finish": "regal_satin", "scatter": "mountain_ambient", "transparency": "opaque_stone"},
        "color_associations": ["imperial red", "throne grey", "mountain purple", "scepter gold", "sky pale blue"],
    },
    "nurturing_abundance": {
        "center": {
            "symbolic_density": 0.8, "arcana_weight": 0.9,
            "esoteric_layer": 0.5, "temporal_register": 0.3,
            "chromatic_intention": 0.65,
        },
        "keywords": [
            "central seated figure surrounded by lush vegetation and flowing water",
            "twelve-star crown creating radial halo above head",
            "wheat field in foreground with ripe golden grain at knee height",
            "waterfall or stream flowing from left background toward viewer",
            "heart-shaped shield with Venus symbol resting against throne base",
        ],
        "optical": {"finish": "garden_dappled", "scatter": "foliage_filtered", "transparency": "water_clear"},
        "color_associations": ["vegetation green", "wheat gold", "water blue", "pomegranate red", "crown silver"],
    },
    "hieratic_transmission": {
        "center": {
            "symbolic_density": 0.8, "arcana_weight": 0.92,
            "esoteric_layer": 0.7, "temporal_register": 0.25,
            "chromatic_intention": 0.5,
        },
        "keywords": [
            "central robed figure between two pillars creating triptych composition",
            "raised right hand with two fingers extended in blessing gesture at head height",
            "two kneeling acolytes at lower-left and lower-right creating triangular group",
            "crossed keys at figure's feet forming X-pattern",
            "triple-tiered crown establishing vertical emphasis in upper third",
        ],
        "optical": {"finish": "cathedral_stone", "scatter": "incense_diffuse", "transparency": "vestment_opaque"},
        "color_associations": ["vestment red", "pillar grey", "key gold-silver", "floor checkered", "crown gold"],
    },
    "balanced_adjudication": {
        "center": {
            "symbolic_density": 0.6, "arcana_weight": 0.88,
            "esoteric_layer": 0.45, "temporal_register": 0.3,
            "chromatic_intention": 0.4,
        },
        "keywords": [
            "central figure holding scales at exact horizontal balance in right hand",
            "upright sword in left hand creating dominant vertical axis",
            "bilateral symmetry with draped curtain backdrop",
            "crown with single square jewel centered on forehead",
            "figure positioned between two columns, throne partially visible",
        ],
        "optical": {"finish": "judicial_matte", "scatter": "even_ambient", "transparency": "veil_translucent"},
        "color_associations": ["robe red-purple", "curtain purple", "sword silver", "scales gold", "veil grey"],
    },

    # --- Duality Compositions ---
    "reciprocal_union": {
        "center": {
            "symbolic_density": 0.75, "arcana_weight": 0.88,
            "esoteric_layer": 0.55, "temporal_register": 0.3,
            "chromatic_intention": 0.6,
        },
        "keywords": [
            "two figures facing each other with angel or winged figure above creating triangle",
            "reciprocal gaze vectors meeting at midpoint between figures",
            "mountain or tree between figures creating vertical bridge element",
            "figure on left before fruit tree, figure on right before flame tree",
            "radiant sun or celestial body centered in upper third above angel",
        ],
        "optical": {"finish": "eden_luminous", "scatter": "celestial_radiance", "transparency": "angel_translucent"},
        "color_associations": ["flesh warm", "angel purple", "sun gold", "tree green", "flame red-orange"],
    },
    "alchemical_balance": {
        "center": {
            "symbolic_density": 0.65, "arcana_weight": 0.85,
            "esoteric_layer": 0.6, "temporal_register": 0.3,
            "chromatic_intention": 0.55,
        },
        "keywords": [
            "winged figure pouring liquid between two vessels creating diagonal flow",
            "one foot on land, one foot in water establishing dual-element grounding",
            "golden path winding from foreground to radiant crown on horizon",
            "triangle within square symbol on figure's chest at heart center",
            "irises or flowers growing at water's edge framing lower composition",
        ],
        "optical": {"finish": "angelic_glow", "scatter": "water_land_gradient", "transparency": "liquid_flowing"},
        "color_associations": ["wing white", "robe white", "water blue", "land green-brown", "path gold"],
    },
    "mirrored_opposition": {
        "center": {
            "symbolic_density": 0.5, "arcana_weight": 0.4,
            "esoteric_layer": 0.3, "temporal_register": 0.35,
            "chromatic_intention": 0.4,
        },
        "keywords": [
            "two identical vessels or swords crossed at center creating X composition",
            "bilateral symmetry with central axis dividing frame into equal halves",
            "figure holding two objects at equal height creating horizontal tension",
            "water or sky visible between separated elements",
            "blindfold or closed eyes indicating internal rather than external focus",
        ],
        "optical": {"finish": "contemplative_matte", "scatter": "even_overcast", "transparency": "blindfold_opaque"},
        "color_associations": ["sword silver", "robe grey-white", "sea grey-blue", "moon silver", "blindfold cloth"],
    },

    # --- Ascension Compositions ---
    "celestial_emanation": {
        "center": {
            "symbolic_density": 0.6, "arcana_weight": 0.9,
            "esoteric_layer": 0.55, "temporal_register": 0.3,
            "chromatic_intention": 0.7,
        },
        "keywords": [
            "kneeling figure pouring water onto land and into pool simultaneously",
            "eight-pointed star centered in upper third radiating light downward",
            "seven smaller stars arranged around central star forming constellation",
            "nude figure establishing vulnerability and openness",
            "bird (ibis) perched in tree at right background creating secondary focal point",
        ],
        "optical": {"finish": "starlight_silver", "scatter": "nocturnal_radiance", "transparency": "water_crystal"},
        "color_associations": ["star gold-white", "water blue-silver", "sky indigo", "land green", "skin warm"],
    },
    "solar_triumph": {
        "center": {
            "symbolic_density": 0.7, "arcana_weight": 0.92,
            "esoteric_layer": 0.5, "temporal_register": 0.3,
            "chromatic_intention": 0.85,
        },
        "keywords": [
            "large radiant sun with face centered in upper 40% of frame",
            "child on white horse in lower third creating innocence focal point",
            "sunflowers turning toward light source along bottom edge",
            "stone wall behind child establishing protected garden space",
            "red banner streaming from figure's hand adding motion vector",
        ],
        "optical": {"finish": "noon_brilliant", "scatter": "solar_omnidirectional", "transparency": "clear_atmosphere"},
        "color_associations": ["sun brilliant gold", "horse white", "banner red", "sunflower yellow", "wall grey"],
    },
    "singular_emergence": {
        "center": {
            "symbolic_density": 0.35, "arcana_weight": 0.45,
            "esoteric_layer": 0.4, "temporal_register": 0.3,
            "chromatic_intention": 0.5,
        },
        "keywords": [
            "single suit object emerging from cloud at frame center",
            "hand extending from cloud grasping or presenting the object",
            "radiant lines emanating from object creating starburst pattern",
            "minimal background — sky gradient or simple landscape below",
            "leaves or flames falling from object indicating elemental nature",
        ],
        "optical": {"finish": "apparition_glow", "scatter": "cloud_diffuse", "transparency": "ethereal_cloud"},
        "color_associations": ["cloud white-grey", "hand flesh", "radiance gold", "sky blue-grey", "element-specific"],
    },

    # --- Descent/Inversion Compositions ---
    "suspended_reversal": {
        "center": {
            "symbolic_density": 0.5, "arcana_weight": 0.88,
            "esoteric_layer": 0.65, "temporal_register": 0.3,
            "chromatic_intention": 0.45,
        },
        "keywords": [
            "figure suspended upside-down from T-shaped wooden beam",
            "right leg crossed behind left forming inverted 4 shape",
            "golden halo or nimbus around inverted head at bottom of frame",
            "serene facial expression despite inverted position",
            "bound ankle with rope but unbound hands indicating voluntary suspension",
        ],
        "optical": {"finish": "woodland_filtered", "scatter": "leaf_dappled", "transparency": "halo_luminous"},
        "color_associations": ["beam brown", "halo gold", "tunic blue", "leggings red", "leaves green"],
    },
    "nocturnal_descent": {
        "center": {
            "symbolic_density": 0.8, "arcana_weight": 0.92,
            "esoteric_layer": 0.7, "temporal_register": 0.3,
            "chromatic_intention": 0.5,
        },
        "keywords": [
            "full moon centered between two towers at horizon line",
            "winding path from foreground receding between towers toward moon",
            "dog and wolf flanking path in lower third creating guardian pair",
            "crayfish emerging from water in extreme foreground at bottom center",
            "moon face in profile with droplets falling (Yod shapes) from lunar disc",
        ],
        "optical": {"finish": "moonlit_silver", "scatter": "lunar_cold", "transparency": "water_dark"},
        "color_associations": ["moon pale gold", "sky deep blue", "tower grey", "water dark blue", "path ochre"],
    },
    "total_prostration": {
        "center": {
            "symbolic_density": 0.6, "arcana_weight": 0.42,
            "esoteric_layer": 0.25, "temporal_register": 0.3,
            "chromatic_intention": 0.35,
        },
        "keywords": [
            "figure lying face-down with ten swords inserted vertically in back",
            "black sky or dark background occupying upper 50% of frame",
            "thin band of golden light at horizon suggesting dawn",
            "red cloth draped over lower body creating sole warm color accent",
            "water body visible at right edge reflecting dark sky",
        ],
        "optical": {"finish": "funereal_matte", "scatter": "pre_dawn_minimal", "transparency": "darkness_opaque"},
        "color_associations": ["sky black", "dawn gold-thin", "blood red", "sword grey", "ground dark brown"],
    },

    # --- Cyclic Compositions ---
    "rotational_fate": {
        "center": {
            "symbolic_density": 0.85, "arcana_weight": 0.95,
            "esoteric_layer": 0.75, "temporal_register": 0.3,
            "chromatic_intention": 0.6,
        },
        "keywords": [
            "large wheel centered in frame with three figures at ascending/descending/apex positions",
            "sphinx at wheel apex holding sword horizontally",
            "serpent descending left side of wheel, Anubis-figure ascending right",
            "four winged creatures in corners (bull, lion, eagle, angel) each with open book",
            "clouds surrounding wheel creating celestial setting",
        ],
        "optical": {"finish": "cosmic_metallic", "scatter": "cloud_volumetric", "transparency": "cloud_layer"},
        "color_associations": ["wheel gold", "sphinx gold-blue", "serpent red", "cloud white-grey", "creature gold"],
    },
    "cosmic_completion": {
        "center": {
            "symbolic_density": 0.85, "arcana_weight": 1.0,
            "esoteric_layer": 0.8, "temporal_register": 0.3,
            "chromatic_intention": 0.75,
        },
        "keywords": [
            "central dancing figure within oval laurel wreath creating mandala",
            "four winged creatures in corners mirroring Wheel of Fortune composition",
            "figure holding two wands creating diagonal X within wreath",
            "red sash or ribbon spiraling around figure implying rotation",
            "wreath bound with red ribbons at top and bottom forming vesica piscis",
        ],
        "optical": {"finish": "triumphant_radiance", "scatter": "omnidirectional_glow", "transparency": "wreath_organic"},
        "color_associations": ["wreath green", "ribbon red", "sash purple", "skin warm", "sky blue-white"],
    },
    "mandala_enclosure": {
        "center": {
            "symbolic_density": 0.75, "arcana_weight": 0.65,
            "esoteric_layer": 0.6, "temporal_register": 0.5,
            "chromatic_intention": 0.65,
        },
        "keywords": [
            "circular arrangement of suit objects creating radial symmetry",
            "central void or focal object at geometric center",
            "objects evenly spaced around circumference at consistent radius",
            "background divided into quadrants or concentric zones",
            "secondary symbols filling spaces between primary objects",
        ],
        "optical": {"finish": "geometric_precise", "scatter": "even_symbolic", "transparency": "layered_meaning"},
        "color_associations": ["suit-specific primary", "gold accents", "background blue-grey", "divider lines", "symbol red-gold"],
    },

    # --- Suit-Specific Compositions ---
    "cups_emotional_landscape": {
        "center": {
            "symbolic_density": 0.55, "arcana_weight": 0.2,
            "esoteric_layer": 0.3, "temporal_register": 0.35,
            "chromatic_intention": 0.55,
        },
        "keywords": [
            "chalices arranged with water flowing between or overflowing",
            "emotional figures in contemplative or celebratory poses",
            "water features — rivers, pools, rain, waterfalls — dominating background",
            "cloud formations carrying cups suggesting dreams or visions",
            "lush vegetation and flowers indicating emotional fertility",
        ],
        "optical": {"finish": "water_reflective", "scatter": "emotional_soft", "transparency": "water_depth"},
        "color_associations": ["water blue", "cup gold", "vegetation green", "skin warm", "cloud white"],
    },
    "swords_intellectual_tension": {
        "center": {
            "symbolic_density": 0.6, "arcana_weight": 0.2,
            "esoteric_layer": 0.3, "temporal_register": 0.35,
            "chromatic_intention": 0.35,
        },
        "keywords": [
            "blades arranged in geometric patterns — parallel, crossed, or radiating",
            "figures in states of conflict, deliberation, or mental anguish",
            "stormy or overcast skies with wind-driven clouds",
            "sharp angular composition with diagonal and vertical emphasis",
            "minimal vegetation — barren ground, rocky terrain, open water",
        ],
        "optical": {"finish": "steel_cold", "scatter": "storm_directional", "transparency": "cloud_heavy"},
        "color_associations": ["blade silver-grey", "sky storm-grey", "cloud dark", "blood red accent", "ground barren"],
    },
    "wands_creative_energy": {
        "center": {
            "symbolic_density": 0.6, "arcana_weight": 0.2,
            "esoteric_layer": 0.3, "temporal_register": 0.35,
            "chromatic_intention": 0.5,
        },
        "keywords": [
            "living wooden staffs with sprouting leaves indicating vital energy",
            "figures in dynamic action poses — striding, competing, defending",
            "fire or sunlight as dominant energy source",
            "rolling landscape with distant mountains suggesting journey",
            "vertical emphasis with staffs creating rhythmic parallel lines",
        ],
        "optical": {"finish": "firelit_warm", "scatter": "adventure_directional", "transparency": "flame_translucent"},
        "color_associations": ["wood brown", "leaf green", "fire orange-red", "sky warm gold", "earth ochre"],
    },
    "pentacles_material_grounding": {
        "center": {
            "symbolic_density": 0.6, "arcana_weight": 0.2,
            "esoteric_layer": 0.35, "temporal_register": 0.35,
            "chromatic_intention": 0.5,
        },
        "keywords": [
            "coin-shaped discs with pentagram inscriptions arranged in stable patterns",
            "figures engaged in craft, commerce, or cultivation",
            "architectural elements — arches, gardens, workshops — indicating built environment",
            "rich textiles, harvested produce, or monetary imagery",
            "grounded composition with low horizon and stable horizontal emphasis",
        ],
        "optical": {"finish": "material_rich", "scatter": "workshop_ambient", "transparency": "earth_opaque"},
        "color_associations": ["coin gold", "earth brown-green", "textile rich-red", "stone grey", "harvest gold-green"],
    },

    # --- Court Card Compositions ---
    "page_discovery": {
        "center": {
            "symbolic_density": 0.45, "arcana_weight": 0.35,
            "esoteric_layer": 0.25, "temporal_register": 0.35,
            "chromatic_intention": 0.45,
        },
        "keywords": [
            "youthful figure standing, gazing at suit object held at eye level",
            "open landscape behind figure suggesting unexplored territory",
            "feet planted on flat ground, body oriented at slight angle to viewer",
            "simple garment with suit-colored accents",
            "single suit object as primary compositional element above center",
        ],
        "optical": {"finish": "morning_fresh", "scatter": "open_field", "transparency": "clear_potential"},
        "color_associations": ["suit-color primary", "garment earth-tones", "landscape green-open", "sky clear", "object gold"],
    },
    "knight_pursuit": {
        "center": {
            "symbolic_density": 0.55, "arcana_weight": 0.4,
            "esoteric_layer": 0.3, "temporal_register": 0.35,
            "chromatic_intention": 0.5,
        },
        "keywords": [
            "armored figure on horseback in dynamic motion, horse rearing or galloping",
            "strong diagonal vector from lower-left to upper-right indicating advance",
            "suit object held high in raised hand creating apex of composition",
            "horse and rider filling 70% of frame establishing dominance",
            "terrain suggesting speed — wind-blown elements, blurred background",
        ],
        "optical": {"finish": "armor_reflective", "scatter": "motion_directional", "transparency": "dust_atmospheric"},
        "color_associations": ["armor silver-suit", "horse suit-colored", "cape flowing", "terrain blur", "sky dynamic"],
    },
    "queen_mastery": {
        "center": {
            "symbolic_density": 0.65, "arcana_weight": 0.45,
            "esoteric_layer": 0.4, "temporal_register": 0.35,
            "chromatic_intention": 0.55,
        },
        "keywords": [
            "seated figure on throne in three-quarter view facing right",
            "suit object held in lap or resting on throne arm at center-body",
            "throne decorated with suit-specific motifs (butterflies/undines/salamanders/gnomes)",
            "natural backdrop appropriate to suit element",
            "crown or circlet indicating mastered authority over suit domain",
        ],
        "optical": {"finish": "court_refined", "scatter": "element_ambient", "transparency": "throne_detail"},
        "color_associations": ["suit-primary dominant", "throne ornate", "crown gold", "backdrop element-specific", "robe rich"],
    },
    "king_dominion": {
        "center": {
            "symbolic_density": 0.7, "arcana_weight": 0.5,
            "esoteric_layer": 0.45, "temporal_register": 0.35,
            "chromatic_intention": 0.55,
        },
        "keywords": [
            "seated figure on massive throne facing forward, direct gaze to viewer",
            "suit object held in right hand, secondary symbol in left",
            "throne scaled larger than queen's, filling more background",
            "suit-element prominent in background — ocean, desert, garden, flames",
            "heavy robe and full regalia indicating maximum material authority",
        ],
        "optical": {"finish": "sovereign_heavy", "scatter": "throne_room_warm", "transparency": "robe_opaque"},
        "color_associations": ["robe suit-primary", "throne gold-stone", "crown heavy-gold", "backdrop element", "scepter gold"],
    },

    # --- Pip Progression Compositions ---
    "singular_offering": {
        "center": {
            "symbolic_density": 0.3, "arcana_weight": 0.15,
            "esoteric_layer": 0.35, "temporal_register": 0.3,
            "chromatic_intention": 0.45,
        },
        "keywords": [
            "single suit object centered with divine hand emerging from cloud",
            "maximum negative space — 70%+ of frame is sky/background",
            "radiant emanation from object creating starburst composition",
            "no human figure present, only hand and object",
            "minimal landscape at bottom edge anchoring celestial scene",
        ],
        "optical": {"finish": "divine_radiant", "scatter": "heavenly_omni", "transparency": "cloud_ethereal"},
        "color_associations": ["object gold", "cloud white", "radiance gold-white", "sky blue", "hand flesh"],
    },
    "conflict_crisis": {
        "center": {
            "symbolic_density": 0.65, "arcana_weight": 0.22,
            "esoteric_layer": 0.2, "temporal_register": 0.35,
            "chromatic_intention": 0.4,
        },
        "keywords": [
            "five suit objects in unstable arrangement suggesting disruption",
            "single figure in defensive or aggressive posture among objects",
            "compositional imbalance — weight shifted to one side",
            "elements of loss visible: spilled cups, fallen pentacles, scattered swords",
            "sky or background suggesting turbulence or approaching storm",
        ],
        "optical": {"finish": "distressed_rough", "scatter": "conflict_harsh", "transparency": "dust_haze"},
        "color_associations": ["storm grey", "blood red", "ground muddy", "object scattered", "figure strained"],
    },
    "abundance_completion": {
        "center": {
            "symbolic_density": 0.8, "arcana_weight": 0.25,
            "esoteric_layer": 0.3, "temporal_register": 0.35,
            "chromatic_intention": 0.55,
        },
        "keywords": [
            "ten suit objects in organized arrangement filling frame",
            "figures in celebration or family grouping below object display",
            "architectural element (arch, rainbow, estate) framing the scene",
            "landscape indicating prosperity — cultivated garden, established home",
            "all objects accounted for — nothing missing, nothing excess",
        ],
        "optical": {"finish": "celebration_warm", "scatter": "prosperity_even", "transparency": "rainbow_prismatic"},
        "color_associations": ["object gold-rich", "family warm", "architecture stone", "garden green", "sky rainbow-arc"],
    },

    # --- Special Compositions ---
    "veiled_intuition": {
        "center": {
            "symbolic_density": 0.65, "arcana_weight": 0.92,
            "esoteric_layer": 0.8, "temporal_register": 0.25,
            "chromatic_intention": 0.5,
        },
        "keywords": [
            "seated figure between two pillars — one black (B), one white (J)",
            "veil stretched between pillar tops with pomegranate and palm pattern",
            "crescent moon at figure's feet, cross on chest",
            "Torah scroll in lap partially concealed by robe",
            "water visible behind veil indicating hidden depths",
        ],
        "optical": {"finish": "temple_cool", "scatter": "veil_filtered", "transparency": "veil_translucent_layered"},
        "color_associations": ["pillar black-white", "veil blue", "robe blue", "cross gold", "moon silver"],
    },
    "chained_bondage": {
        "center": {
            "symbolic_density": 0.75, "arcana_weight": 0.9,
            "esoteric_layer": 0.65, "temporal_register": 0.3,
            "chromatic_intention": 0.55,
        },
        "keywords": [
            "large horned figure perched on pedestal dominating upper frame",
            "two smaller naked figures chained to pedestal base by loose chains",
            "inverted pentagram above horned figure's head",
            "bat wings spread creating dark canopy over composition",
            "torch held inverted in figure's left hand — flame pointing down",
        ],
        "optical": {"finish": "infernal_glow", "scatter": "torch_underlighting", "transparency": "shadow_dense"},
        "color_associations": ["darkness black", "flesh exposed", "chain grey", "torch orange", "pentagram inverted"],
    },
    "chariot_triumph": {
        "center": {
            "symbolic_density": 0.8, "arcana_weight": 0.92,
            "esoteric_layer": 0.55, "temporal_register": 0.3,
            "chromatic_intention": 0.6,
        },
        "keywords": [
            "armored figure standing in chariot beneath star canopy",
            "two sphinxes (one black, one white) at chariot front creating duality base",
            "city skyline receding behind figure establishing conquest context",
            "winged sun disc on chariot front at figure's waist height",
            "scepter in hand, square on chest, crescent moons on shoulders",
        ],
        "optical": {"finish": "martial_gleaming", "scatter": "city_atmospheric", "transparency": "canopy_starlit"},
        "color_associations": ["armor silver-blue", "sphinx black-white", "city grey", "canopy star-blue", "chariot gold"],
    },
    "hermetic_solitude": {
        "center": {
            "symbolic_density": 0.45, "arcana_weight": 0.88,
            "esoteric_layer": 0.6, "temporal_register": 0.25,
            "chromatic_intention": 0.35,
        },
        "keywords": [
            "solitary robed figure on mountain peak holding lantern at head height",
            "staff in left hand providing walking support on steep terrain",
            "lantern containing six-pointed star casting focused downward light",
            "vast empty mountain landscape below and behind figure",
            "grey-blue palette with lantern as sole warm light source",
        ],
        "optical": {"finish": "mountain_austere", "scatter": "lantern_focused", "transparency": "mist_mountain"},
        "color_associations": ["robe grey", "lantern warm gold", "mountain blue-grey", "snow white", "sky dark blue"],
    },
}

# ============================================================================
# 78-Card Catalog
# ============================================================================
# Each card maps to: 5D coordinates, primary visual type, compositional
# geometry specification, and suit/element/astrological associations.
# Coordinates encode the card's structural visual properties, NOT meaning.

TAROT_CARDS = {
    # === MAJOR ARCANA (0-XXI) ===
    "the_fool": {
        "number": 0, "arcana": "major", "name": "The Fool",
        "coordinates": {"symbolic_density": 0.5, "arcana_weight": 0.95, "esoteric_layer": 0.4, "temporal_register": 0.3, "chromatic_intention": 0.55},
        "primary_visual_type": "liminal_precipice",
        "compositional_geometry": "figure at cliff edge at frame right-of-center, diagonal falling vector from upper-left, small dog at heel, bundle on staff creating counterbalance arc, vast sky occupying upper 65% of frame",
        "element": "air", "planet": "uranus", "hebrew_letter": "Aleph", "tree_path": 11,
    },
    "the_magician": {
        "number": 1, "arcana": "major", "name": "The Magician",
        "coordinates": {"symbolic_density": 0.7, "arcana_weight": 0.95, "esoteric_layer": 0.65, "temporal_register": 0.3, "chromatic_intention": 0.6},
        "primary_visual_type": "singular_emergence",
        "compositional_geometry": "figure centered with right hand raised holding wand toward sky, left hand pointing to earth creating vertical axis, table before figure displaying all four suit objects, infinity symbol above head, garden of roses and lilies framing lower edge",
        "element": "air", "planet": "mercury", "hebrew_letter": "Beth", "tree_path": 12,
    },
    "the_high_priestess": {
        "number": 2, "arcana": "major", "name": "The High Priestess",
        "coordinates": {"symbolic_density": 0.65, "arcana_weight": 0.92, "esoteric_layer": 0.8, "temporal_register": 0.25, "chromatic_intention": 0.5},
        "primary_visual_type": "veiled_intuition",
        "compositional_geometry": "seated figure between B and J pillars, veil with pomegranate pattern stretched between pillar tops, crescent moon at feet, Torah scroll partially hidden in lap, water visible behind veil",
        "element": "water", "planet": "moon", "hebrew_letter": "Gimel", "tree_path": 13,
    },
    "the_empress": {
        "number": 3, "arcana": "major", "name": "The Empress",
        "coordinates": {"symbolic_density": 0.8, "arcana_weight": 0.9, "esoteric_layer": 0.5, "temporal_register": 0.3, "chromatic_intention": 0.65},
        "primary_visual_type": "nurturing_abundance",
        "compositional_geometry": "seated figure in lush garden, twelve-star crown, wheat field at knee height, waterfall flowing from left background, Venus shield resting against throne base, heart-shaped shield visible",
        "element": "earth", "planet": "venus", "hebrew_letter": "Daleth", "tree_path": 14,
    },
    "the_emperor": {
        "number": 4, "arcana": "major", "name": "The Emperor",
        "coordinates": {"symbolic_density": 0.75, "arcana_weight": 0.9, "esoteric_layer": 0.5, "temporal_register": 0.3, "chromatic_intention": 0.55},
        "primary_visual_type": "enthroned_authority",
        "compositional_geometry": "central figure on stone throne with ram-head arm carvings, ankh scepter in right hand, orb in left, mountain range backdrop, red robe dominant in lower 60%, long white beard",
        "element": "fire", "planet": "aries", "hebrew_letter": "Heh", "tree_path": 15,
    },
    "the_hierophant": {
        "number": 5, "arcana": "major", "name": "The Hierophant",
        "coordinates": {"symbolic_density": 0.8, "arcana_weight": 0.92, "esoteric_layer": 0.7, "temporal_register": 0.25, "chromatic_intention": 0.5},
        "primary_visual_type": "hieratic_transmission",
        "compositional_geometry": "central robed figure between two grey pillars, two-finger blessing gesture raised at head height, two tonsured acolytes kneeling in lower corners creating triangle, crossed keys at feet, triple crown",
        "element": "earth", "planet": "taurus", "hebrew_letter": "Vav", "tree_path": 16,
    },
    "the_lovers": {
        "number": 6, "arcana": "major", "name": "The Lovers",
        "coordinates": {"symbolic_density": 0.75, "arcana_weight": 0.88, "esoteric_layer": 0.55, "temporal_register": 0.3, "chromatic_intention": 0.6},
        "primary_visual_type": "reciprocal_union",
        "compositional_geometry": "two figures facing each other with angel above creating triangle, reciprocal gaze vectors, tree of knowledge behind left figure, tree of life behind right figure, radiant sun above angel",
        "element": "air", "planet": "gemini", "hebrew_letter": "Zayin", "tree_path": 17,
    },
    "the_chariot": {
        "number": 7, "arcana": "major", "name": "The Chariot",
        "coordinates": {"symbolic_density": 0.8, "arcana_weight": 0.92, "esoteric_layer": 0.55, "temporal_register": 0.3, "chromatic_intention": 0.6},
        "primary_visual_type": "chariot_triumph",
        "compositional_geometry": "armored figure standing in stone chariot beneath star canopy, black and white sphinxes at front, city receding behind, winged sun disc on chariot front, scepter in hand",
        "element": "water", "planet": "cancer", "hebrew_letter": "Cheth", "tree_path": 18,
    },
    "strength": {
        "number": 8, "arcana": "major", "name": "Strength",
        "coordinates": {"symbolic_density": 0.5, "arcana_weight": 0.88, "esoteric_layer": 0.45, "temporal_register": 0.3, "chromatic_intention": 0.55},
        "primary_visual_type": "alchemical_balance",
        "compositional_geometry": "figure gently closing lion's mouth with bare hands, infinity symbol above head, garland of flowers connecting figure to lion, rolling green hills background, white robe with floral belt",
        "element": "fire", "planet": "leo", "hebrew_letter": "Teth", "tree_path": 19,
    },
    "the_hermit": {
        "number": 9, "arcana": "major", "name": "The Hermit",
        "coordinates": {"symbolic_density": 0.45, "arcana_weight": 0.88, "esoteric_layer": 0.6, "temporal_register": 0.25, "chromatic_intention": 0.35},
        "primary_visual_type": "hermetic_solitude",
        "compositional_geometry": "solitary robed figure on mountain peak, lantern held at head height containing six-pointed star, staff in left hand, vast empty mountain landscape below, grey-blue palette with lantern as sole warm source",
        "element": "earth", "planet": "virgo", "hebrew_letter": "Yod", "tree_path": 20,
    },
    "wheel_of_fortune": {
        "number": 10, "arcana": "major", "name": "Wheel of Fortune",
        "coordinates": {"symbolic_density": 0.85, "arcana_weight": 0.95, "esoteric_layer": 0.75, "temporal_register": 0.3, "chromatic_intention": 0.6},
        "primary_visual_type": "rotational_fate",
        "compositional_geometry": "large wheel centered in frame, sphinx at apex with sword, serpent descending left, Anubis ascending right, four winged creatures in corners with open books, Hebrew and alchemical letters on wheel rim",
        "element": "fire", "planet": "jupiter", "hebrew_letter": "Kaph", "tree_path": 21,
    },
    "justice": {
        "number": 11, "arcana": "major", "name": "Justice",
        "coordinates": {"symbolic_density": 0.6, "arcana_weight": 0.88, "esoteric_layer": 0.45, "temporal_register": 0.3, "chromatic_intention": 0.4},
        "primary_visual_type": "balanced_adjudication",
        "compositional_geometry": "central figure with scales in right hand at horizontal balance, upright sword in left hand, bilateral symmetry, purple curtain backdrop, square jewel crown, two columns flanking",
        "element": "air", "planet": "libra", "hebrew_letter": "Lamed", "tree_path": 22,
    },
    "the_hanged_man": {
        "number": 12, "arcana": "major", "name": "The Hanged Man",
        "coordinates": {"symbolic_density": 0.5, "arcana_weight": 0.88, "esoteric_layer": 0.65, "temporal_register": 0.3, "chromatic_intention": 0.45},
        "primary_visual_type": "suspended_reversal",
        "compositional_geometry": "figure suspended upside-down from T-beam, right leg crossed behind left forming inverted 4, golden halo around head at frame bottom, serene expression, loose hands",
        "element": "water", "planet": "neptune", "hebrew_letter": "Mem", "tree_path": 23,
    },
    "death": {
        "number": 13, "arcana": "major", "name": "Death",
        "coordinates": {"symbolic_density": 0.7, "arcana_weight": 0.95, "esoteric_layer": 0.55, "temporal_register": 0.3, "chromatic_intention": 0.45},
        "primary_visual_type": "metamorphic_transition",
        "compositional_geometry": "skeletal rider on pale horse moving left-to-right, fallen king, praying bishop, standing maiden, child with flowers in progressive states, sun rising between twin towers, black banner with white rose",
        "element": "water", "planet": "scorpio", "hebrew_letter": "Nun", "tree_path": 24,
    },
    "temperance": {
        "number": 14, "arcana": "major", "name": "Temperance",
        "coordinates": {"symbolic_density": 0.65, "arcana_weight": 0.85, "esoteric_layer": 0.6, "temporal_register": 0.3, "chromatic_intention": 0.55},
        "primary_visual_type": "alchemical_balance",
        "compositional_geometry": "winged figure pouring liquid between two cups creating diagonal flow, one foot on land one in water, golden path winding to horizon crown, triangle-in-square on chest, irises at water's edge",
        "element": "fire", "planet": "sagittarius", "hebrew_letter": "Samekh", "tree_path": 25,
    },
    "the_devil": {
        "number": 15, "arcana": "major", "name": "The Devil",
        "coordinates": {"symbolic_density": 0.75, "arcana_weight": 0.9, "esoteric_layer": 0.65, "temporal_register": 0.3, "chromatic_intention": 0.55},
        "primary_visual_type": "chained_bondage",
        "compositional_geometry": "large horned figure on pedestal dominating upper frame, two naked figures chained loosely to pedestal base, inverted pentagram above head, bat wings spread as dark canopy, inverted torch in left hand",
        "element": "earth", "planet": "capricorn", "hebrew_letter": "Ayin", "tree_path": 26,
    },
    "the_tower": {
        "number": 16, "arcana": "major", "name": "The Tower",
        "coordinates": {"symbolic_density": 0.85, "arcana_weight": 1.0, "esoteric_layer": 0.6, "temporal_register": 0.3, "chromatic_intention": 0.7},
        "primary_visual_type": "catastrophic_rupture",
        "compositional_geometry": "stone tower centered and bisected by lightning at 30° from upper-right, two figures falling at mirrored 45° vectors, crown displaced 15° from apex, 22 Yod flames across field, dark storm upper 25%",
        "element": "fire", "planet": "mars", "hebrew_letter": "Peh", "tree_path": 27,
    },
    "the_star": {
        "number": 17, "arcana": "major", "name": "The Star",
        "coordinates": {"symbolic_density": 0.6, "arcana_weight": 0.9, "esoteric_layer": 0.55, "temporal_register": 0.3, "chromatic_intention": 0.7},
        "primary_visual_type": "celestial_emanation",
        "compositional_geometry": "kneeling nude figure pouring water onto land and into pool, eight-pointed star centered in upper third, seven smaller stars around it, ibis in tree at right, calm night sky",
        "element": "air", "planet": "aquarius", "hebrew_letter": "Tzaddi", "tree_path": 28,
    },
    "the_moon": {
        "number": 18, "arcana": "major", "name": "The Moon",
        "coordinates": {"symbolic_density": 0.8, "arcana_weight": 0.92, "esoteric_layer": 0.7, "temporal_register": 0.3, "chromatic_intention": 0.5},
        "primary_visual_type": "nocturnal_descent",
        "compositional_geometry": "full moon with face between two towers at horizon, winding path from foreground between towers, dog and wolf flanking path, crayfish emerging from water at bottom center, Yod droplets from moon",
        "element": "water", "planet": "pisces", "hebrew_letter": "Qoph", "tree_path": 29,
    },
    "the_sun": {
        "number": 19, "arcana": "major", "name": "The Sun",
        "coordinates": {"symbolic_density": 0.7, "arcana_weight": 0.92, "esoteric_layer": 0.5, "temporal_register": 0.3, "chromatic_intention": 0.85},
        "primary_visual_type": "solar_triumph",
        "compositional_geometry": "large radiant sun with face in upper 40%, child on white horse in lower third, sunflowers along bottom edge, stone wall behind child, red banner streaming from hand",
        "element": "fire", "planet": "sun", "hebrew_letter": "Resh", "tree_path": 30,
    },
    "judgement": {
        "number": 20, "arcana": "major", "name": "Judgement",
        "coordinates": {"symbolic_density": 0.75, "arcana_weight": 0.95, "esoteric_layer": 0.6, "temporal_register": 0.3, "chromatic_intention": 0.55},
        "primary_visual_type": "celestial_emanation",
        "compositional_geometry": "angel with trumpet in upper third blowing downward, nude figures rising from coffins in lower half — man, woman, child with arms raised, mountains in background, flag with red cross on trumpet",
        "element": "fire", "planet": "pluto", "hebrew_letter": "Shin", "tree_path": 31,
    },
    "the_world": {
        "number": 21, "arcana": "major", "name": "The World",
        "coordinates": {"symbolic_density": 0.85, "arcana_weight": 1.0, "esoteric_layer": 0.8, "temporal_register": 0.3, "chromatic_intention": 0.75},
        "primary_visual_type": "cosmic_completion",
        "compositional_geometry": "dancing figure within oval laurel wreath as mandala, four winged creatures in corners, two wands held creating diagonal X, red sash spiraling around figure, wreath bound at top and bottom with red ribbons",
        "element": "earth", "planet": "saturn", "hebrew_letter": "Tav", "tree_path": 32,
    },

    # === MINOR ARCANA — CUPS ===
    "ace_of_cups": {
        "number": 1, "arcana": "minor", "suit": "cups", "name": "Ace of Cups",
        "coordinates": {"symbolic_density": 0.4, "arcana_weight": 0.15, "esoteric_layer": 0.4, "temporal_register": 0.3, "chromatic_intention": 0.5},
        "primary_visual_type": "singular_offering",
        "compositional_geometry": "hand from cloud offering overflowing chalice at frame center, five streams of water cascading down, dove descending with communion wafer, lotus flowers on water surface below, W-shaped water symbol on cup",
    },
    "two_of_cups": {
        "number": 2, "arcana": "minor", "suit": "cups", "name": "Two of Cups",
        "coordinates": {"symbolic_density": 0.55, "arcana_weight": 0.2, "esoteric_layer": 0.3, "temporal_register": 0.35, "chromatic_intention": 0.5},
        "primary_visual_type": "reciprocal_union",
        "compositional_geometry": "two figures facing each other exchanging cups, caduceus with winged lion head rising between them, equal compositional weight left and right, architectural backdrop suggesting courtyard",
    },
    "three_of_cups": {
        "number": 3, "arcana": "minor", "suit": "cups", "name": "Three of Cups",
        "coordinates": {"symbolic_density": 0.55, "arcana_weight": 0.2, "esoteric_layer": 0.2, "temporal_register": 0.35, "chromatic_intention": 0.55},
        "primary_visual_type": "cups_emotional_landscape",
        "compositional_geometry": "three figures in circle raising cups overhead, dancing in garden with pumpkins and grapes at feet, garlands connecting figures, triangular composition",
    },
    "four_of_cups": {
        "number": 4, "arcana": "minor", "suit": "cups", "name": "Four of Cups",
        "coordinates": {"symbolic_density": 0.45, "arcana_weight": 0.2, "esoteric_layer": 0.25, "temporal_register": 0.35, "chromatic_intention": 0.4},
        "primary_visual_type": "cups_emotional_landscape",
        "compositional_geometry": "seated figure under tree with crossed arms, three cups in foreground row, fourth cup offered by hand from cloud at right which figure ignores, contemplative inward gaze",
    },
    "five_of_cups": {
        "number": 5, "arcana": "minor", "suit": "cups", "name": "Five of Cups",
        "coordinates": {"symbolic_density": 0.55, "arcana_weight": 0.22, "esoteric_layer": 0.2, "temporal_register": 0.35, "chromatic_intention": 0.35},
        "primary_visual_type": "conflict_crisis",
        "compositional_geometry": "cloaked figure with bowed head facing three spilled cups, two upright cups behind figure unseen, bridge over river in background, grey overcast sky",
    },
    "six_of_cups": {
        "number": 6, "arcana": "minor", "suit": "cups", "name": "Six of Cups",
        "coordinates": {"symbolic_density": 0.6, "arcana_weight": 0.2, "esoteric_layer": 0.2, "temporal_register": 0.3, "chromatic_intention": 0.5},
        "primary_visual_type": "cups_emotional_landscape",
        "compositional_geometry": "child offering cup with white flower to smaller child, six cups filled with flowers arranged in garden setting, old house and guardian figure in background, warm nostalgic palette",
    },
    "seven_of_cups": {
        "number": 7, "arcana": "minor", "suit": "cups", "name": "Seven of Cups",
        "coordinates": {"symbolic_density": 0.8, "arcana_weight": 0.22, "esoteric_layer": 0.35, "temporal_register": 0.35, "chromatic_intention": 0.55},
        "primary_visual_type": "cups_emotional_landscape",
        "compositional_geometry": "silhouetted figure facing seven cups floating in clouds, each cup containing different vision: castle, jewels, wreath, dragon, head, snake, glowing figure — arranged in pyramid formation",
    },
    "eight_of_cups": {
        "number": 8, "arcana": "minor", "suit": "cups", "name": "Eight of Cups",
        "coordinates": {"symbolic_density": 0.55, "arcana_weight": 0.2, "esoteric_layer": 0.3, "temporal_register": 0.35, "chromatic_intention": 0.4},
        "primary_visual_type": "hermetic_solitude",
        "compositional_geometry": "cloaked figure walking away from eight stacked cups (5 bottom row, 3 top with gap), heading toward mountains under eclipse moon, night sky with moon partially hidden",
    },
    "nine_of_cups": {
        "number": 9, "arcana": "minor", "suit": "cups", "name": "Nine of Cups",
        "coordinates": {"symbolic_density": 0.55, "arcana_weight": 0.2, "esoteric_layer": 0.2, "temporal_register": 0.35, "chromatic_intention": 0.55},
        "primary_visual_type": "abundance_completion",
        "compositional_geometry": "seated figure with crossed arms and satisfied expression, nine cups arranged in arc on shelf behind at head height, blue draped table or backdrop, figure centered below cup display",
    },
    "ten_of_cups": {
        "number": 10, "arcana": "minor", "suit": "cups", "name": "Ten of Cups",
        "coordinates": {"symbolic_density": 0.65, "arcana_weight": 0.25, "esoteric_layer": 0.2, "temporal_register": 0.35, "chromatic_intention": 0.65},
        "primary_visual_type": "abundance_completion",
        "compositional_geometry": "couple with raised arms beneath rainbow arc containing ten cups, two dancing children at right, cottage and river landscape, lush green rolling hills, rainbow spanning full width",
    },

    # === MINOR ARCANA — SWORDS ===
    "ace_of_swords": {
        "number": 1, "arcana": "minor", "suit": "swords", "name": "Ace of Swords",
        "coordinates": {"symbolic_density": 0.4, "arcana_weight": 0.15, "esoteric_layer": 0.4, "temporal_register": 0.3, "chromatic_intention": 0.4},
        "primary_visual_type": "singular_offering",
        "compositional_geometry": "hand from cloud gripping upright sword crowned with golden crown, olive branch on left and palm frond on right hanging from crown, six Yod drops falling, grey mountain peaks below",
    },
    "two_of_swords": {
        "number": 2, "arcana": "minor", "suit": "swords", "name": "Two of Swords",
        "coordinates": {"symbolic_density": 0.45, "arcana_weight": 0.2, "esoteric_layer": 0.25, "temporal_register": 0.35, "chromatic_intention": 0.35},
        "primary_visual_type": "mirrored_opposition",
        "compositional_geometry": "blindfolded seated figure holding two crossed swords at equal height creating X over chest, crescent moon at upper right, calm sea with rocky islands behind, perfect bilateral symmetry",
    },
    "three_of_swords": {
        "number": 3, "arcana": "minor", "suit": "swords", "name": "Three of Swords",
        "coordinates": {"symbolic_density": 0.35, "arcana_weight": 0.18, "esoteric_layer": 0.2, "temporal_register": 0.35, "chromatic_intention": 0.3},
        "primary_visual_type": "swords_intellectual_tension",
        "compositional_geometry": "large red heart centered in frame pierced by three swords — one vertical, two diagonal creating symmetric fan, heavy rain and grey storm clouds filling background, no figures present",
    },
    "four_of_swords": {
        "number": 4, "arcana": "minor", "suit": "swords", "name": "Four of Swords",
        "coordinates": {"symbolic_density": 0.5, "arcana_weight": 0.2, "esoteric_layer": 0.3, "temporal_register": 0.3, "chromatic_intention": 0.35},
        "primary_visual_type": "swords_intellectual_tension",
        "compositional_geometry": "recumbent effigy figure on stone tomb in profile, three swords on wall above, one sword beneath tomb, stained glass window at left showing kneeling figure, church or chapel interior",
    },
    "five_of_swords": {
        "number": 5, "arcana": "minor", "suit": "swords", "name": "Five of Swords",
        "coordinates": {"symbolic_density": 0.55, "arcana_weight": 0.22, "esoteric_layer": 0.2, "temporal_register": 0.35, "chromatic_intention": 0.35},
        "primary_visual_type": "conflict_crisis",
        "compositional_geometry": "foreground figure holding three swords with smirk looking back, two retreating figures in middle distance with bowed heads, two swords on ground, jagged storm clouds clearing",
    },
    "six_of_swords": {
        "number": 6, "arcana": "minor", "suit": "swords", "name": "Six of Swords",
        "coordinates": {"symbolic_density": 0.5, "arcana_weight": 0.2, "esoteric_layer": 0.25, "temporal_register": 0.35, "chromatic_intention": 0.4},
        "primary_visual_type": "swords_intellectual_tension",
        "compositional_geometry": "ferryman poling boat across water, cloaked figure and child seated in bow, six swords standing upright in boat hull, choppy water on right transitioning to calm water on left, distant shore ahead",
    },
    "seven_of_swords": {
        "number": 7, "arcana": "minor", "suit": "swords", "name": "Seven of Swords",
        "coordinates": {"symbolic_density": 0.55, "arcana_weight": 0.2, "esoteric_layer": 0.2, "temporal_register": 0.35, "chromatic_intention": 0.4},
        "primary_visual_type": "swords_intellectual_tension",
        "compositional_geometry": "figure tiptoeing away carrying five swords, two swords left standing behind in camp, looking back over shoulder, military tents in background, yellow sky suggesting dawn",
    },
    "eight_of_swords": {
        "number": 8, "arcana": "minor", "suit": "swords", "name": "Eight of Swords",
        "coordinates": {"symbolic_density": 0.55, "arcana_weight": 0.2, "esoteric_layer": 0.2, "temporal_register": 0.35, "chromatic_intention": 0.3},
        "primary_visual_type": "swords_intellectual_tension",
        "compositional_geometry": "blindfolded and loosely bound figure surrounded by eight swords forming fence, muddy water at feet, castle on distant cliff, grey overcast sky, figure slightly off-center left",
    },
    "nine_of_swords": {
        "number": 9, "arcana": "minor", "suit": "swords", "name": "Nine of Swords",
        "coordinates": {"symbolic_density": 0.55, "arcana_weight": 0.2, "esoteric_layer": 0.2, "temporal_register": 0.35, "chromatic_intention": 0.3},
        "primary_visual_type": "swords_intellectual_tension",
        "compositional_geometry": "figure sitting upright in bed with head in hands, nine swords in horizontal row on black wall behind, quilt decorated with astrological and rose patterns, complete darkness beyond swords",
    },
    "ten_of_swords": {
        "number": 10, "arcana": "minor", "suit": "swords", "name": "Ten of Swords",
        "coordinates": {"symbolic_density": 0.6, "arcana_weight": 0.25, "esoteric_layer": 0.25, "temporal_register": 0.35, "chromatic_intention": 0.35},
        "primary_visual_type": "total_prostration",
        "compositional_geometry": "figure lying face-down with ten swords in back, black sky upper 50%, thin golden band at horizon, red cloth over lower body, still water at right edge, hand making blessing gesture",
    },

    # === MINOR ARCANA — WANDS ===
    "ace_of_wands": {
        "number": 1, "arcana": "minor", "suit": "wands", "name": "Ace of Wands",
        "coordinates": {"symbolic_density": 0.4, "arcana_weight": 0.15, "esoteric_layer": 0.4, "temporal_register": 0.3, "chromatic_intention": 0.5},
        "primary_visual_type": "singular_offering",
        "compositional_geometry": "hand from cloud gripping living wooden wand with sprouting leaves, eighteen Yod-shaped leaves falling, castle on distant hill, river flowing through green landscape below",
    },
    "two_of_wands": {
        "number": 2, "arcana": "minor", "suit": "wands", "name": "Two of Wands",
        "coordinates": {"symbolic_density": 0.5, "arcana_weight": 0.2, "esoteric_layer": 0.25, "temporal_register": 0.35, "chromatic_intention": 0.45},
        "primary_visual_type": "wands_creative_energy",
        "compositional_geometry": "figure on castle battlement holding globe in right hand, wand in left, second wand mounted to wall, gazing out over sea and mountains, red roses and lilies in stone wall holder",
    },
    "three_of_wands": {
        "number": 3, "arcana": "minor", "suit": "wands", "name": "Three of Wands",
        "coordinates": {"symbolic_density": 0.5, "arcana_weight": 0.2, "esoteric_layer": 0.25, "temporal_register": 0.35, "chromatic_intention": 0.45},
        "primary_visual_type": "wands_creative_energy",
        "compositional_geometry": "figure standing on cliff edge looking over sea with three ships, three wands planted in ground beside figure, golden cloak billowing, back to viewer showing expansive seascape",
    },
    "four_of_wands": {
        "number": 4, "arcana": "minor", "suit": "wands", "name": "Four of Wands",
        "coordinates": {"symbolic_density": 0.6, "arcana_weight": 0.2, "esoteric_layer": 0.2, "temporal_register": 0.35, "chromatic_intention": 0.55},
        "primary_visual_type": "wands_creative_energy",
        "compositional_geometry": "four wands forming gateway or canopy with garland stretched between tops, two figures celebrating beneath with raised bouquets, castle or estate in background, festive atmosphere",
    },
    "five_of_wands": {
        "number": 5, "arcana": "minor", "suit": "wands", "name": "Five of Wands",
        "coordinates": {"symbolic_density": 0.6, "arcana_weight": 0.22, "esoteric_layer": 0.2, "temporal_register": 0.35, "chromatic_intention": 0.45},
        "primary_visual_type": "conflict_crisis",
        "compositional_geometry": "five figures each wielding a wand in chaotic melee, wands crossing at various angles creating compositional chaos, no clear winner, varied colored tunics, open ground",
    },
    "six_of_wands": {
        "number": 6, "arcana": "minor", "suit": "wands", "name": "Six of Wands",
        "coordinates": {"symbolic_density": 0.6, "arcana_weight": 0.2, "esoteric_layer": 0.2, "temporal_register": 0.35, "chromatic_intention": 0.5},
        "primary_visual_type": "wands_creative_energy",
        "compositional_geometry": "mounted figure wearing laurel wreath with wand topped by another wreath, five followers on foot carrying wands alongside, procession moving left to right, celebratory parade composition",
    },
    "seven_of_wands": {
        "number": 7, "arcana": "minor", "suit": "wands", "name": "Seven of Wands",
        "coordinates": {"symbolic_density": 0.55, "arcana_weight": 0.2, "esoteric_layer": 0.2, "temporal_register": 0.35, "chromatic_intention": 0.45},
        "primary_visual_type": "wands_creative_energy",
        "compositional_geometry": "figure on elevated ground defending with wand against six wands rising from below, high ground advantage visible, determined expression, mismatched shoes, steep hillside",
    },
    "eight_of_wands": {
        "number": 8, "arcana": "minor", "suit": "wands", "name": "Eight of Wands",
        "coordinates": {"symbolic_density": 0.4, "arcana_weight": 0.18, "esoteric_layer": 0.2, "temporal_register": 0.35, "chromatic_intention": 0.45},
        "primary_visual_type": "wands_creative_energy",
        "compositional_geometry": "eight wands flying diagonally through clear sky from upper-left to lower-right, no figures present, river and green landscape below, sense of swift motion and arrival",
    },
    "nine_of_wands": {
        "number": 9, "arcana": "minor", "suit": "wands", "name": "Nine of Wands",
        "coordinates": {"symbolic_density": 0.5, "arcana_weight": 0.2, "esoteric_layer": 0.2, "temporal_register": 0.35, "chromatic_intention": 0.4},
        "primary_visual_type": "wands_creative_energy",
        "compositional_geometry": "bandaged figure leaning on wand, eight wands forming fence behind as barrier, wary expression looking left, defensive stance but still standing, worn but undefeated",
    },
    "ten_of_wands": {
        "number": 10, "arcana": "minor", "suit": "wands", "name": "Ten of Wands",
        "coordinates": {"symbolic_density": 0.55, "arcana_weight": 0.2, "esoteric_layer": 0.2, "temporal_register": 0.35, "chromatic_intention": 0.4},
        "primary_visual_type": "wands_creative_energy",
        "compositional_geometry": "figure bent forward carrying bundle of ten wands, walking toward town in distance, wands obscuring vision creating top-heavy composition, effortful stride, green fields alongside path",
    },

    # === MINOR ARCANA — PENTACLES ===
    "ace_of_pentacles": {
        "number": 1, "arcana": "minor", "suit": "pentacles", "name": "Ace of Pentacles",
        "coordinates": {"symbolic_density": 0.4, "arcana_weight": 0.15, "esoteric_layer": 0.4, "temporal_register": 0.3, "chromatic_intention": 0.5},
        "primary_visual_type": "singular_offering",
        "compositional_geometry": "hand from cloud presenting golden pentacle disc, garden below with hedge archway leading to mountains, lilies and green hedge creating ordered nature, path through arch",
    },
    "two_of_pentacles": {
        "number": 2, "arcana": "minor", "suit": "pentacles", "name": "Two of Pentacles",
        "coordinates": {"symbolic_density": 0.5, "arcana_weight": 0.2, "esoteric_layer": 0.25, "temporal_register": 0.35, "chromatic_intention": 0.45},
        "primary_visual_type": "pentacles_material_grounding",
        "compositional_geometry": "dancing figure juggling two pentacles connected by infinity ribbon, ships riding waves in background sea, figure in jester-like hat, weight shifting creating S-curve body line",
    },
    "three_of_pentacles": {
        "number": 3, "arcana": "minor", "suit": "pentacles", "name": "Three of Pentacles",
        "coordinates": {"symbolic_density": 0.55, "arcana_weight": 0.2, "esoteric_layer": 0.25, "temporal_register": 0.3, "chromatic_intention": 0.45},
        "primary_visual_type": "pentacles_material_grounding",
        "compositional_geometry": "stonemason on bench working on cathedral arch, monk and architect consulting plans below, three pentacles carved in arch above, Gothic architectural interior, collaborative workshop scene",
    },
    "four_of_pentacles": {
        "number": 4, "arcana": "minor", "suit": "pentacles", "name": "Four of Pentacles",
        "coordinates": {"symbolic_density": 0.5, "arcana_weight": 0.2, "esoteric_layer": 0.2, "temporal_register": 0.35, "chromatic_intention": 0.4},
        "primary_visual_type": "pentacles_material_grounding",
        "compositional_geometry": "crowned figure seated with pentacle clasped on head, one under each foot, one clutched to chest, city skyline behind, possessive grip creating closed body language, isolated figure",
    },
    "five_of_pentacles": {
        "number": 5, "arcana": "minor", "suit": "pentacles", "name": "Five of Pentacles",
        "coordinates": {"symbolic_density": 0.55, "arcana_weight": 0.22, "esoteric_layer": 0.25, "temporal_register": 0.35, "chromatic_intention": 0.35},
        "primary_visual_type": "conflict_crisis",
        "compositional_geometry": "two impoverished figures walking through snow past lit stained-glass church window, five pentacles in window arrangement, one figure on crutches, both in tattered clothing, not looking at window",
    },
    "six_of_pentacles": {
        "number": 6, "arcana": "minor", "suit": "pentacles", "name": "Six of Pentacles",
        "coordinates": {"symbolic_density": 0.55, "arcana_weight": 0.2, "esoteric_layer": 0.25, "temporal_register": 0.35, "chromatic_intention": 0.45},
        "primary_visual_type": "pentacles_material_grounding",
        "compositional_geometry": "merchant figure with balanced scales distributing coins to two kneeling figures, six pentacles arranged in two vertical columns, hierarchical composition with giver above receivers",
    },
    "seven_of_pentacles": {
        "number": 7, "arcana": "minor", "suit": "pentacles", "name": "Seven of Pentacles",
        "coordinates": {"symbolic_density": 0.5, "arcana_weight": 0.2, "esoteric_layer": 0.2, "temporal_register": 0.35, "chromatic_intention": 0.45},
        "primary_visual_type": "pentacles_material_grounding",
        "compositional_geometry": "figure leaning on hoe gazing at bush bearing seven pentacles, one pentacle at feet, six on plant, contemplative pause in garden work, green abundant garden, patient waiting pose",
    },
    "eight_of_pentacles": {
        "number": 8, "arcana": "minor", "suit": "pentacles", "name": "Eight of Pentacles",
        "coordinates": {"symbolic_density": 0.55, "arcana_weight": 0.2, "esoteric_layer": 0.2, "temporal_register": 0.35, "chromatic_intention": 0.45},
        "primary_visual_type": "pentacles_material_grounding",
        "compositional_geometry": "craftsman at workbench carving pentacle, six completed pentacles displayed vertically on post, one in progress, town in far background, focused diligent work posture, tools visible",
    },
    "nine_of_pentacles": {
        "number": 9, "arcana": "minor", "suit": "pentacles", "name": "Nine of Pentacles",
        "coordinates": {"symbolic_density": 0.6, "arcana_weight": 0.2, "esoteric_layer": 0.25, "temporal_register": 0.35, "chromatic_intention": 0.55},
        "primary_visual_type": "pentacles_material_grounding",
        "compositional_geometry": "elegant figure in vineyard with hooded falcon on gloved hand, nine pentacles in grapevines at varying heights, snail at feet, manor house in background, abundant harvest scene, refined solitary enjoyment",
    },
    "ten_of_pentacles": {
        "number": 10, "arcana": "minor", "suit": "pentacles", "name": "Ten of Pentacles",
        "coordinates": {"symbolic_density": 0.75, "arcana_weight": 0.25, "esoteric_layer": 0.3, "temporal_register": 0.35, "chromatic_intention": 0.55},
        "primary_visual_type": "abundance_completion",
        "compositional_geometry": "multigenerational scene in estate courtyard — elder seated with dogs, couple at archway, child touching dog, ten pentacles arranged in Tree of Life pattern overlaying scene, coat of arms on arch",
    },

    # === COURT CARDS — CUPS ===
    "page_of_cups": {
        "number": 11, "arcana": "minor", "suit": "cups", "name": "Page of Cups",
        "coordinates": {"symbolic_density": 0.4, "arcana_weight": 0.3, "esoteric_layer": 0.25, "temporal_register": 0.35, "chromatic_intention": 0.5},
        "primary_visual_type": "page_discovery",
        "compositional_geometry": "youthful figure in floral tunic holding cup from which fish emerges, standing at sea edge, surprised but curious expression, waves at feet",
    },
    "knight_of_cups": {
        "number": 12, "arcana": "minor", "suit": "cups", "name": "Knight of Cups",
        "coordinates": {"symbolic_density": 0.5, "arcana_weight": 0.38, "esoteric_layer": 0.3, "temporal_register": 0.35, "chromatic_intention": 0.5},
        "primary_visual_type": "knight_pursuit",
        "compositional_geometry": "mounted figure on white horse advancing at walk, cup extended forward as offering, winged helmet, river and distant cliffs, calm deliberate motion rather than charge",
    },
    "queen_of_cups": {
        "number": 13, "arcana": "minor", "suit": "cups", "name": "Queen of Cups",
        "coordinates": {"symbolic_density": 0.6, "arcana_weight": 0.42, "esoteric_layer": 0.4, "temporal_register": 0.35, "chromatic_intention": 0.55},
        "primary_visual_type": "queen_mastery",
        "compositional_geometry": "seated figure on ornate throne at water's edge, contemplating elaborate closed cup with angel handles, cherub-carved throne, pebbled shore, calm sea extending to horizon",
    },
    "king_of_cups": {
        "number": 14, "arcana": "minor", "suit": "cups", "name": "King of Cups",
        "coordinates": {"symbolic_density": 0.6, "arcana_weight": 0.48, "esoteric_layer": 0.4, "temporal_register": 0.35, "chromatic_intention": 0.5},
        "primary_visual_type": "king_dominion",
        "compositional_geometry": "figure on throne floating on turbulent sea, cup in right hand, scepter in left, fish amulet around neck, ship at left and dolphin at right in background waves, calm amid chaos",
    },

    # === COURT CARDS — SWORDS ===
    "page_of_swords": {
        "number": 11, "arcana": "minor", "suit": "swords", "name": "Page of Swords",
        "coordinates": {"symbolic_density": 0.4, "arcana_weight": 0.3, "esoteric_layer": 0.25, "temporal_register": 0.35, "chromatic_intention": 0.4},
        "primary_visual_type": "page_discovery",
        "compositional_geometry": "youthful figure on windswept hilltop holding sword upright, wind-blown hair and clothing, birds in turbulent sky, looking back over shoulder, restless alert stance",
    },
    "knight_of_swords": {
        "number": 12, "arcana": "minor", "suit": "swords", "name": "Knight of Swords",
        "coordinates": {"symbolic_density": 0.55, "arcana_weight": 0.38, "esoteric_layer": 0.3, "temporal_register": 0.35, "chromatic_intention": 0.4},
        "primary_visual_type": "knight_pursuit",
        "compositional_geometry": "armored figure on charging horse at full gallop, sword raised high, cape streaming behind, storm clouds and wind-bent trees, maximum forward momentum, horse's hooves barely touching ground",
    },
    "queen_of_swords": {
        "number": 13, "arcana": "minor", "suit": "swords", "name": "Queen of Swords",
        "coordinates": {"symbolic_density": 0.55, "arcana_weight": 0.42, "esoteric_layer": 0.35, "temporal_register": 0.35, "chromatic_intention": 0.4},
        "primary_visual_type": "queen_mastery",
        "compositional_geometry": "seated figure on stone throne with upright sword in right hand, left hand raised palm open, butterfly and bird carved throne, single cloud above, stern clear-eyed expression",
    },
    "king_of_swords": {
        "number": 14, "arcana": "minor", "suit": "swords", "name": "King of Swords",
        "coordinates": {"symbolic_density": 0.6, "arcana_weight": 0.48, "esoteric_layer": 0.4, "temporal_register": 0.35, "chromatic_intention": 0.4},
        "primary_visual_type": "king_dominion",
        "compositional_geometry": "figure on stone throne holding upright sword slightly angled right, butterfly motifs on throne back, wind-blown trees and clouds behind, direct authoritative gaze, blue and purple robes",
    },

    # === COURT CARDS — WANDS ===
    "page_of_wands": {
        "number": 11, "arcana": "minor", "suit": "wands", "name": "Page of Wands",
        "coordinates": {"symbolic_density": 0.4, "arcana_weight": 0.3, "esoteric_layer": 0.25, "temporal_register": 0.35, "chromatic_intention": 0.5},
        "primary_visual_type": "page_discovery",
        "compositional_geometry": "youthful figure in desert landscape examining sprouting wand held upright, salamanders on tunic, three pyramids in background, wide hat with feather, curious enthusiastic gaze at wand",
    },
    "knight_of_wands": {
        "number": 12, "arcana": "minor", "suit": "wands", "name": "Knight of Wands",
        "coordinates": {"symbolic_density": 0.55, "arcana_weight": 0.38, "esoteric_layer": 0.3, "temporal_register": 0.35, "chromatic_intention": 0.5},
        "primary_visual_type": "knight_pursuit",
        "compositional_geometry": "armored figure on rearing horse brandishing sprouting wand, salamanders on armor and horse caparison, desert pyramids in background, horse mid-leap, fiery determination",
    },
    "queen_of_wands": {
        "number": 13, "arcana": "minor", "suit": "wands", "name": "Queen of Wands",
        "coordinates": {"symbolic_density": 0.6, "arcana_weight": 0.42, "esoteric_layer": 0.35, "temporal_register": 0.35, "chromatic_intention": 0.55},
        "primary_visual_type": "queen_mastery",
        "compositional_geometry": "seated figure on throne flanked by lions, sunflower in left hand, wand in right, black cat at feet, sunflowers on throne back, warm confident open expression, desert yellow backdrop",
    },
    "king_of_wands": {
        "number": 14, "arcana": "minor", "suit": "wands", "name": "King of Wands",
        "coordinates": {"symbolic_density": 0.6, "arcana_weight": 0.48, "esoteric_layer": 0.35, "temporal_register": 0.35, "chromatic_intention": 0.5},
        "primary_visual_type": "king_dominion",
        "compositional_geometry": "figure on throne with living sprouting wand, small salamander at feet, lion and salamander carvings on throne, red robe over armor, forward-leaning engaged posture, crown of flames",
    },

    # === COURT CARDS — PENTACLES ===
    "page_of_pentacles": {
        "number": 11, "arcana": "minor", "suit": "pentacles", "name": "Page of Pentacles",
        "coordinates": {"symbolic_density": 0.4, "arcana_weight": 0.3, "esoteric_layer": 0.25, "temporal_register": 0.35, "chromatic_intention": 0.45},
        "primary_visual_type": "page_discovery",
        "compositional_geometry": "youthful figure in green field gazing at pentacle held up at eye level, cultivated landscape behind, mountain path, plowed fields, trees, studious careful examination of disc",
    },
    "knight_of_pentacles": {
        "number": 12, "arcana": "minor", "suit": "pentacles", "name": "Knight of Pentacles",
        "coordinates": {"symbolic_density": 0.5, "arcana_weight": 0.38, "esoteric_layer": 0.3, "temporal_register": 0.35, "chromatic_intention": 0.45},
        "primary_visual_type": "knight_pursuit",
        "compositional_geometry": "armored figure on standing heavy horse, pentacle held carefully in both hands, plowed field in background, oak leaves on helmet and horse gear, horse at standstill — patience not charge",
    },
    "queen_of_pentacles": {
        "number": 13, "arcana": "minor", "suit": "pentacles", "name": "Queen of Pentacles",
        "coordinates": {"symbolic_density": 0.6, "arcana_weight": 0.42, "esoteric_layer": 0.35, "temporal_register": 0.35, "chromatic_intention": 0.5},
        "primary_visual_type": "queen_mastery",
        "compositional_geometry": "seated figure on stone throne in lush garden, pentacle resting in lap, rabbit at lower right, rose arbor overhead, fruit trees and flowers surrounding, abundant cultivated paradise",
    },
    "king_of_pentacles": {
        "number": 14, "arcana": "minor", "suit": "pentacles", "name": "King of Pentacles",
        "coordinates": {"symbolic_density": 0.65, "arcana_weight": 0.48, "esoteric_layer": 0.35, "temporal_register": 0.35, "chromatic_intention": 0.5},
        "primary_visual_type": "king_dominion",
        "compositional_geometry": "figure on massive throne with pentacle in lap and scepter in hand, grape-vine carved throne and armor, castle visible behind, bull heads on throne arms, feet resting on bull-decorated footrest, maximum material authority",
    },
}

# ============================================================================
# Canonical States (Named Aesthetic Anchors)
# ============================================================================

TAROT_CANONICAL_STATES = {
    "pure_major_archetype": {"symbolic_density": 0.85, "arcana_weight": 1.0, "esoteric_layer": 0.7, "temporal_register": 0.3, "chromatic_intention": 0.65},
    "pip_simplicity": {"symbolic_density": 0.3, "arcana_weight": 0.1, "esoteric_layer": 0.15, "temporal_register": 0.3, "chromatic_intention": 0.35},
    "court_formality": {"symbolic_density": 0.6, "arcana_weight": 0.45, "esoteric_layer": 0.35, "temporal_register": 0.35, "chromatic_intention": 0.5},
    "thoth_esoteric": {"symbolic_density": 0.9, "arcana_weight": 0.8, "esoteric_layer": 0.95, "temporal_register": 0.55, "chromatic_intention": 0.85},
    "marseille_woodcut": {"symbolic_density": 0.5, "arcana_weight": 0.7, "esoteric_layer": 0.15, "temporal_register": 0.0, "chromatic_intention": 0.2},
    "modern_minimal": {"symbolic_density": 0.25, "arcana_weight": 0.5, "esoteric_layer": 0.1, "temporal_register": 1.0, "chromatic_intention": 0.7},
    "ritual_ceremonial": {"symbolic_density": 0.8, "arcana_weight": 0.9, "esoteric_layer": 0.85, "temporal_register": 0.2, "chromatic_intention": 0.55},
    "narrative_tableau": {"symbolic_density": 0.7, "arcana_weight": 0.3, "esoteric_layer": 0.2, "temporal_register": 0.35, "chromatic_intention": 0.5},
    "chromatic_prismatic": {"symbolic_density": 0.6, "arcana_weight": 0.5, "esoteric_layer": 0.4, "temporal_register": 0.7, "chromatic_intention": 1.0},
    "dark_nocturnal": {"symbolic_density": 0.7, "arcana_weight": 0.8, "esoteric_layer": 0.6, "temporal_register": 0.3, "chromatic_intention": 0.3},
}

# ============================================================================
# Rhythmic Presets (Phase 2.6)
# ============================================================================

TAROT_RHYTHMIC_PRESETS = {
    "arcana_breathing": {
        "period": 22,
        "state_a": "pip_simplicity",
        "state_b": "pure_major_archetype",
        "pattern": "sinusoidal",
        "description": "Oscillation between pip minimalism and full major arcana density — 22 steps matching major arcana count",
    },
    "esoteric_pulse": {
        "period": 16,
        "state_a": "marseille_woodcut",
        "state_b": "thoth_esoteric",
        "pattern": "sinusoidal",
        "description": "Pulse between flat iconographic tradition and deep Kabbalistic overlay",
    },
    "temporal_drift": {
        "period": 24,
        "state_a": "marseille_woodcut",
        "state_b": "modern_minimal",
        "pattern": "sinusoidal",
        "description": "Drift across art-historical periods from medieval woodcut to contemporary abstraction",
    },
    "ritual_tide": {
        "period": 20,
        "state_a": "narrative_tableau",
        "state_b": "ritual_ceremonial",
        "pattern": "triangular",
        "description": "Triangular wave between secular narrative and sacred ceremonial registers",
    },
    "chromatic_cycle": {
        "period": 12,
        "state_a": "dark_nocturnal",
        "state_b": "chromatic_prismatic",
        "pattern": "sinusoidal",
        "description": "Color system oscillation from restricted nocturnal palette to full prismatic expression",
    },
}

# ============================================================================
# Visual Vocabulary Descriptors
# ============================================================================

TAROT_VISUAL_VOCABULARY = {
    "compositional_structure": [
        "bilateral symmetry — figure centered between twin pillars or flanking elements",
        "ascending triangle — three points creating upward momentum",
        "descending triangle — inverted stability, weight settling downward",
        "radial mandala — circular arrangement with central void or focus",
        "diagonal vector — falling, rising, or crossing energy line",
        "triptych — three vertical divisions with center dominant",
        "horizon bisection — earth below sky above at golden ratio",
        "vignette enclosure — oval or circular frame containing central image",
        "processional — left-to-right movement implying narrative progression",
        "vertical axis mundi — sky-figure-earth creating world pillar",
    ],
    "figure_placement": [
        "enthroned center — sovereign position, direct viewer address",
        "cliff edge — liminal threshold, one foot in void",
        "suspended inversion — hanged or floating figure, reversed perspective",
        "prostrate ground — horizontal figure, earth contact, surrender",
        "mounted advance — figure on animal, directional movement",
        "kneeling supplication — lowered position, upward gaze",
        "dancing ecstasy — dynamic spiral or circular body line",
        "solitary elevation — mountaintop, tower, raised platform",
    ],
    "symbolic_density_spectrum": [
        "bare — single object, maximum negative space, divine simplicity",
        "sparse — object and hand, minimal context, potent gesture",
        "moderate — figure with 2-3 symbolic attributes and simple setting",
        "rich — figure with multiple symbols, detailed environment",
        "saturated — every element carries meaning, horror vacui, dense coding",
    ],
    "light_and_shadow": [
        "solar radiance — omnidirectional warm light, noon clarity",
        "lunar reflection — cold indirect light, silver-blue cast",
        "lantern focus — single point warm source, surrounding darkness",
        "lightning flash — momentary harsh illumination, extreme contrast",
        "starlight scatter — multiple faint point sources, subtle cool glow",
        "torch underlight — upward-cast warm glow, dramatic shadows above",
        "dawn gradient — horizontal warm band at horizon, darkening above",
        "celestial aureole — golden halo or nimbus around sacred element",
    ],
    "elemental_register": [
        "fire — active, transformative, upward-rising, warm spectrum",
        "water — reflective, flowing, depth-creating, cool spectrum",
        "air — expansive, intellectual, sky-dominant, clear spectrum",
        "earth — grounded, material, textured surface, warm-neutral spectrum",
    ],
}

# ============================================================================
# Helper Functions
# ============================================================================

def _euclidean_distance(coords_a: dict, coords_b: dict) -> float:
    return math.sqrt(sum(
        (coords_a.get(p, 0) - coords_b.get(p, 0)) ** 2
        for p in TAROT_PARAMETER_NAMES
    ))

def _nearest_visual_type(coords: dict) -> tuple:
    best_id, best_dist = None, float("inf")
    for vid, vdata in TAROT_VISUAL_TYPES.items():
        d = _euclidean_distance(coords, vdata["center"])
        if d < best_dist:
            best_id, best_dist = vid, d
    return best_id, best_dist

def _find_card(query: str) -> dict | None:
    q = query.lower().strip().replace(" ", "_").replace("'", "")
    # Direct key match
    if q in TAROT_CARDS:
        return TAROT_CARDS[q]
    # Match by name
    for cid, cdata in TAROT_CARDS.items():
        if cdata["name"].lower().replace(" ", "_").replace("'", "") == q:
            return {**cdata, "_card_id": cid}
        if cdata["name"].lower() == query.lower().strip():
            return {**cdata, "_card_id": cid}
    # Fuzzy: check if query is substring of card name
    for cid, cdata in TAROT_CARDS.items():
        if q in cid or q in cdata["name"].lower():
            return {**cdata, "_card_id": cid}
    return None

def _sinusoidal_interp(coords_a: dict, coords_b: dict, t: float) -> dict:
    """Sinusoidal interpolation: t in [0, 1] maps one half-cycle."""
    s = 0.5 * (1 - math.cos(math.pi * t))
    return {
        p: coords_a[p] + s * (coords_b[p] - coords_a[p])
        for p in TAROT_PARAMETER_NAMES
    }

def _triangular_interp(coords_a: dict, coords_b: dict, t: float) -> dict:
    s = 2 * t if t < 0.5 else 2 * (1 - t)
    return {
        p: coords_a[p] + s * (coords_b[p] - coords_a[p])
        for p in TAROT_PARAMETER_NAMES
    }

def _apply_tradition(coords: dict, tradition: str) -> dict:
    """Bias coordinates toward a deck tradition's characteristic values."""
    if tradition not in DECK_TRADITIONS:
        return coords
    t = DECK_TRADITIONS[tradition]
    result = dict(coords)
    # Blend toward tradition biases (30% influence)
    blend = 0.3
    result["temporal_register"] = coords["temporal_register"] * (1 - blend) + t["temporal_register_bias"] * blend
    result["esoteric_layer"] = coords["esoteric_layer"] * (1 - blend) + t["esoteric_layer_bias"] * blend
    result["chromatic_intention"] = coords["chromatic_intention"] * (1 - blend) + t["chromatic_intention_bias"] * blend
    return result


# ============================================================================
# Layer 1 Tools — Pure Taxonomy (0 tokens)
# ============================================================================

@mcp.tool()
def get_server_info() -> str:
    """
    Get server metadata and capabilities.

    Layer 1: Pure reference (0 tokens).
    """
    return json.dumps({
        "name": "tarot-visual-vocabulary",
        "version": SERVER_VERSION,
        "validation_date": VALIDATION_DATE,
        "dimensionality": TAROT_DIMENSIONALITY,
        "parameter_names": TAROT_PARAMETER_NAMES,
        "total_cards": len(TAROT_CARDS),
        "total_visual_types": len(TAROT_VISUAL_TYPES),
        "total_canonical_states": len(TAROT_CANONICAL_STATES),
        "total_rhythmic_presets": len(TAROT_RHYTHMIC_PRESETS),
        "deck_traditions": list(DECK_TRADITIONS.keys()),
        "architecture": {
            "layer_1": "Pure taxonomy — card catalog, visual types, vocabulary (0 tokens)",
            "layer_2": "Deterministic ops — decompose, trajectories, rhythmic, attractors (0 tokens)",
            "layer_3": "Claude synthesis — creative reinterpretation (~100-200 tokens)",
        },
        "composition_notes": [
            "Composes with stage_lighting for dramatic chiaroscuro on Major Arcana",
            "Composes with film_color_grading for period-appropriate color science",
            "Composes with heraldic_blazonry for suit symbol placement rules",
            "Composes with patina_weathering for aged card surface authenticity",
        ],
    }, indent=2)


@mcp.tool()
def get_card(card_name: str, tradition: str = "") -> str:
    """
    Look up a specific tarot card by name and return its complete visual specification.

    Layer 1: Pure taxonomy lookup (0 tokens).

    Args:
        card_name: Card name (e.g. "The Tower", "Seven of Cups", "Knight of Wands")
        tradition: Optional deck tradition to bias coordinates: marseille, rider_waite_smith, thoth, contemporary

    Returns full 5D coordinates, compositional geometry, primary visual type,
    and esoteric associations. The compositional_geometry field contains
    explicit geometric specifications ready for image generation.
    """
    card = _find_card(card_name)
    if card is None:
        return json.dumps({"error": f"Card not found: '{card_name}'", "hint": "Try full name like 'The Tower', 'Ace of Cups', 'Queen of Swords'"})

    coords = dict(card["coordinates"])
    if tradition:
        coords = _apply_tradition(coords, tradition)

    vtype_id, vtype_dist = _nearest_visual_type(coords)
    vtype_data = TAROT_VISUAL_TYPES.get(vtype_id, {})

    result = {
        "name": card["name"],
        "number": card["number"],
        "arcana": card["arcana"],
        "coordinates": {k: round(v, 4) for k, v in coords.items()},
        "compositional_geometry": card["compositional_geometry"],
        "primary_visual_type": card["primary_visual_type"],
        "visual_type_keywords": vtype_data.get("keywords", []),
        "visual_type_optical": vtype_data.get("optical", {}),
        "color_associations": vtype_data.get("color_associations", []),
        "parameter_names": TAROT_PARAMETER_NAMES,
    }

    if tradition:
        result["tradition"] = tradition
        result["tradition_description"] = DECK_TRADITIONS[tradition]["description"]

    if "suit" in card:
        result["suit"] = card["suit"]
    if "element" in card:
        result["element"] = card["element"]
    if "planet" in card:
        result["planet"] = card["planet"]
    if "hebrew_letter" in card:
        result["hebrew_letter"] = card["hebrew_letter"]
    if "tree_path" in card:
        result["tree_path"] = card["tree_path"]

    return json.dumps(result, indent=2)


@mcp.tool()
def list_cards(filter_arcana: str = "", filter_suit: str = "") -> str:
    """
    List all 78 cards with coordinates, optionally filtered by arcana or suit.

    Layer 1: Pure taxonomy lookup (0 tokens).

    Args:
        filter_arcana: "major" or "minor" (empty = all)
        filter_suit: "cups", "swords", "wands", or "pentacles" (empty = all)
    """
    results = {}
    for cid, cdata in TAROT_CARDS.items():
        if filter_arcana and cdata["arcana"] != filter_arcana:
            continue
        if filter_suit and cdata.get("suit", "") != filter_suit:
            continue
        results[cid] = {
            "name": cdata["name"],
            "number": cdata["number"],
            "arcana": cdata["arcana"],
            "coordinates": cdata["coordinates"],
            "primary_visual_type": cdata["primary_visual_type"],
        }
        if "suit" in cdata:
            results[cid]["suit"] = cdata["suit"]

    return json.dumps({
        "cards": results,
        "total": len(results),
        "filters_applied": {"arcana": filter_arcana or "all", "suit": filter_suit or "all"},
    }, indent=2)


@mcp.tool()
def get_visual_types() -> str:
    """
    List all 35 tarot visual types with keywords and optical properties.

    Layer 1: Pure taxonomy lookup (0 tokens).
    """
    result = {}
    for vid, vdata in TAROT_VISUAL_TYPES.items():
        result[vid] = {
            "center": vdata["center"],
            "keywords": vdata["keywords"],
            "optical": vdata["optical"],
            "color_associations": vdata["color_associations"],
        }
    return json.dumps({
        "visual_types": result,
        "total_types": len(result),
        "parameter_names": TAROT_PARAMETER_NAMES,
    }, indent=2)


@mcp.tool()
def get_canonical_states() -> str:
    """
    List all 10 canonical tarot aesthetic states with 5D coordinates.

    Layer 1: Pure taxonomy lookup (0 tokens).
    """
    result = {}
    for sid, coords in TAROT_CANONICAL_STATES.items():
        vtype, vdist = _nearest_visual_type(coords)
        result[sid] = {
            "coordinates": coords,
            "nearest_visual_type": vtype,
            "visual_distance": round(vdist, 4),
        }
    return json.dumps({
        "canonical_states": result,
        "parameter_names": TAROT_PARAMETER_NAMES,
        "dimensionality": TAROT_DIMENSIONALITY,
        "total_states": len(result),
    }, indent=2)


@mcp.tool()
def get_deck_traditions() -> str:
    """
    List available deck traditions with their coordinate biases.

    Layer 1: Pure taxonomy lookup (0 tokens).
    """
    return json.dumps({
        "traditions": DECK_TRADITIONS,
        "usage": "Pass tradition name to get_card() or enhance_tarot_prompt() to bias output toward that deck's visual grammar",
    }, indent=2)


@mcp.tool()
def get_visual_vocabulary() -> str:
    """
    Return complete tarot visual vocabulary organized by category.

    Layer 1: Pure taxonomy lookup (0 tokens).

    Categories: compositional_structure, figure_placement,
    symbolic_density_spectrum, light_and_shadow, elemental_register.
    """
    return json.dumps({
        "vocabulary": TAROT_VISUAL_VOCABULARY,
        "total_terms": sum(len(v) for v in TAROT_VISUAL_VOCABULARY.values()),
        "categories": list(TAROT_VISUAL_VOCABULARY.keys()),
    }, indent=2)


# ============================================================================
# Layer 2 Tools — Deterministic Computation (0 tokens)
# ============================================================================

@mcp.tool()
def decompose_tarot_intent(description: str) -> str:
    """
    Decompose natural language into tarot 5D coordinates via keyword matching.

    Layer 2: Deterministic classification (0 tokens).

    Args:
        description: Natural language description (e.g. "dark mystical occult symbols",
                     "bright joyful celebration", "lonely mountain wisdom")

    Returns matching visual types ranked by keyword overlap score.
    """
    tokens = set(description.lower().split())

    # Build keyword index from visual types
    matches = []
    for vid, vdata in TAROT_VISUAL_TYPES.items():
        score = 0
        matched_keywords = []
        all_kw_text = " ".join(vdata["keywords"]).lower()
        for token in tokens:
            if token in all_kw_text:
                score += 1
                matched_keywords.append(token)
        # Also check color associations
        color_text = " ".join(vdata.get("color_associations", [])).lower()
        for token in tokens:
            if token in color_text:
                score += 0.5
                if token not in matched_keywords:
                    matched_keywords.append(token)

        if score > 0:
            matches.append({
                "visual_type": vid,
                "score": score,
                "matched_keywords": matched_keywords,
                "center": vdata["center"],
                "optical": vdata["optical"],
                "color_associations": vdata["color_associations"],
            })

    matches.sort(key=lambda x: x["score"], reverse=True)

    return json.dumps({
        "intent": description,
        "matches": matches[:10],
        "total_matches": len(matches),
        "parameter_names": TAROT_PARAMETER_NAMES,
    }, indent=2)


@mcp.tool()
def compute_card_distance(card_a: str, card_b: str) -> str:
    """
    Compute Euclidean distance between two cards in 5D parameter space.

    Layer 2: Deterministic computation (0 tokens).

    Args:
        card_a: First card name
        card_b: Second card name
    """
    ca = _find_card(card_a)
    cb = _find_card(card_b)
    if ca is None:
        return json.dumps({"error": f"Card not found: '{card_a}'"})
    if cb is None:
        return json.dumps({"error": f"Card not found: '{card_b}'"})

    dist = _euclidean_distance(ca["coordinates"], cb["coordinates"])
    per_param = {
        p: round(abs(ca["coordinates"][p] - cb["coordinates"][p]), 4)
        for p in TAROT_PARAMETER_NAMES
    }
    max_param = max(per_param, key=per_param.get)

    return json.dumps({
        "card_a": ca["name"],
        "card_b": cb["name"],
        "distance": round(dist, 4),
        "per_parameter_delta": per_param,
        "maximum_divergence_parameter": max_param,
        "coordinates_a": ca["coordinates"],
        "coordinates_b": cb["coordinates"],
    }, indent=2)


@mcp.tool()
def compute_card_trajectory(card_a: str, card_b: str, steps: int = 10) -> str:
    """
    Compute smooth trajectory between two cards through 5D parameter space.

    Layer 2: Deterministic interpolation (0 tokens).

    Args:
        card_a: Starting card
        card_b: Target card
        steps: Number of interpolation steps (default 10)
    """
    ca = _find_card(card_a)
    cb = _find_card(card_b)
    if ca is None:
        return json.dumps({"error": f"Card not found: '{card_a}'"})
    if cb is None:
        return json.dumps({"error": f"Card not found: '{card_b}'"})

    trajectory = []
    for i in range(steps + 1):
        t = i / steps
        coords = _sinusoidal_interp(ca["coordinates"], cb["coordinates"], t)
        vtype, vdist = _nearest_visual_type(coords)
        trajectory.append({
            "step": i,
            "t": round(t, 3),
            "coordinates": {k: round(v, 4) for k, v in coords.items()},
            "nearest_visual_type": vtype,
            "visual_distance": round(vdist, 4),
        })

    return json.dumps({
        "card_a": ca["name"],
        "card_b": cb["name"],
        "steps": steps,
        "trajectory": trajectory,
        "parameter_names": TAROT_PARAMETER_NAMES,
    }, indent=2)


@mcp.tool()
def find_nearby_cards(card_name: str, max_results: int = 5) -> str:
    """
    Find cards nearest to the given card in 5D parameter space.

    Layer 2: Deterministic distance computation (0 tokens).

    Args:
        card_name: Reference card
        max_results: Number of nearest neighbors to return
    """
    ref = _find_card(card_name)
    if ref is None:
        return json.dumps({"error": f"Card not found: '{card_name}'"})

    distances = []
    for cid, cdata in TAROT_CARDS.items():
        if cdata["name"] == ref["name"]:
            continue
        d = _euclidean_distance(ref["coordinates"], cdata["coordinates"])
        distances.append({
            "card_id": cid,
            "name": cdata["name"],
            "distance": round(d, 4),
            "arcana": cdata["arcana"],
            "suit": cdata.get("suit", ""),
        })

    distances.sort(key=lambda x: x["distance"])

    return json.dumps({
        "reference_card": ref["name"],
        "nearest": distances[:max_results],
        "total_evaluated": len(distances),
    }, indent=2)


@mcp.tool()
def list_rhythmic_presets() -> str:
    """
    List all 5 rhythmic presets for tarot aesthetic oscillation.

    Layer 2: Pure lookup (0 tokens).

    Presets oscillate between two canonical tarot states, creating
    temporal aesthetic composition suitable for animation keyframes.
    """
    result = {}
    for name, cfg in TAROT_RHYTHMIC_PRESETS.items():
        result[name] = {
            "period": cfg["period"],
            "state_a": cfg["state_a"],
            "state_b": cfg["state_b"],
            "pattern": cfg["pattern"],
            "description": cfg["description"],
        }
    return json.dumps({
        "presets": result,
        "total_presets": len(result),
        "periods": sorted(set(c["period"] for c in TAROT_RHYTHMIC_PRESETS.values())),
    }, indent=2)


@mcp.tool()
def apply_rhythmic_preset(preset_name: str) -> str:
    """
    Apply a curated tarot rhythmic pattern preset.

    Layer 2: Deterministic sequence generation (0 tokens).

    Generates a complete oscillation sequence over one full period.
    """
    if preset_name not in TAROT_RHYTHMIC_PRESETS:
        return json.dumps({
            "error": f"Preset not found: '{preset_name}'",
            "available": list(TAROT_RHYTHMIC_PRESETS.keys()),
        })

    cfg = TAROT_RHYTHMIC_PRESETS[preset_name]
    coords_a = TAROT_CANONICAL_STATES[cfg["state_a"]]
    coords_b = TAROT_CANONICAL_STATES[cfg["state_b"]]
    period = cfg["period"]
    interp_fn = _sinusoidal_interp if cfg["pattern"] == "sinusoidal" else _triangular_interp

    sequence = []
    for i in range(period):
        t = i / period
        coords = interp_fn(coords_a, coords_b, t)
        vtype, vdist = _nearest_visual_type(coords)
        sequence.append({
            "step": i,
            "phase": round(t, 4),
            "coordinates": {k: round(v, 4) for k, v in coords.items()},
            "nearest_visual_type": vtype,
            "visual_distance": round(vdist, 4),
        })

    return json.dumps({
        "preset": preset_name,
        "period": period,
        "pattern": cfg["pattern"],
        "description": cfg["description"],
        "state_a": cfg["state_a"],
        "state_b": cfg["state_b"],
        "sequence": sequence,
        "parameter_names": TAROT_PARAMETER_NAMES,
    }, indent=2)


@mcp.tool()
def generate_attractor_prompt(coordinates: str, mode: str = "composite") -> str:
    """
    Generate image generation prompt from 5D tarot coordinates.

    Layer 2: Deterministic vocabulary extraction (0 tokens).

    Args:
        coordinates: JSON string of 5D coordinates, e.g. '{"symbolic_density": 0.8, "arcana_weight": 0.9, ...}'
        mode: "composite" (single prompt), "split_view" (two-panel), or "sequence" (animation frames)
    """
    try:
        coords = json.loads(coordinates) if isinstance(coordinates, str) else coordinates
    except json.JSONDecodeError:
        return json.dumps({"error": "Invalid JSON coordinates"})

    vtype_id, vtype_dist = _nearest_visual_type(coords)
    vtype = TAROT_VISUAL_TYPES[vtype_id]

    # Extract vocabulary based on coordinate values
    density_idx = min(4, int(coords.get("symbolic_density", 0.5) * 5))
    density_desc = TAROT_VISUAL_VOCABULARY["symbolic_density_spectrum"][density_idx]

    light_idx = min(7, int(coords.get("chromatic_intention", 0.5) * 8))
    light_desc = TAROT_VISUAL_VOCABULARY["light_and_shadow"][light_idx]

    element_idx = min(3, int(coords.get("arcana_weight", 0.5) * 4))
    element_desc = TAROT_VISUAL_VOCABULARY["elemental_register"][element_idx]

    result = {
        "mode": mode,
        "coordinates": coords,
        "nearest_visual_type": vtype_id,
        "visual_distance": round(vtype_dist, 4),
        "keywords": vtype["keywords"],
        "optical": vtype["optical"],
        "color_associations": vtype["color_associations"],
        "vocabulary_extraction": {
            "density": density_desc,
            "light": light_desc,
            "element": element_desc,
        },
    }

    if mode == "composite":
        result["prompt_components"] = {
            "structure": vtype["keywords"][0] if vtype["keywords"] else "",
            "detail_1": vtype["keywords"][1] if len(vtype["keywords"]) > 1 else "",
            "detail_2": vtype["keywords"][2] if len(vtype["keywords"]) > 2 else "",
            "atmosphere": f"{light_desc} | {vtype['optical']['finish']}",
            "palette": ", ".join(vtype["color_associations"]),
        }

    return json.dumps(result, indent=2)


@mcp.tool()
def get_domain_registry_config() -> str:
    """
    Return Tier 4D integration configuration for compositional limit cycles.

    Layer 2: Pure lookup (0 tokens).

    Returns the domain signature for registering with
    aesthetic-dynamics-core multi-domain composition.
    """
    return json.dumps({
        "domain_id": "tarot_visual_vocabulary",
        "parameter_names": TAROT_PARAMETER_NAMES,
        "dimensionality": TAROT_DIMENSIONALITY,
        "bounds": PARAMETER_BOUNDS,
        "canonical_states": {k: v for k, v in TAROT_CANONICAL_STATES.items()},
        "rhythmic_presets": {
            name: {
                "period": cfg["period"],
                "state_a": TAROT_CANONICAL_STATES[cfg["state_a"]],
                "state_b": TAROT_CANONICAL_STATES[cfg["state_b"]],
            }
            for name, cfg in TAROT_RHYTHMIC_PRESETS.items()
        },
        "composition_type": "morphism",
        "direction": "bidirectional",
        "reversibility": "reversible",
        "formality_level": 0.75,
        "primary_units": "cards, visual_types, compositional_geometry, symbolic_vocabulary, optical_properties",
    }, indent=2)


# ============================================================================
# Layer 3 Tool — Claude Synthesis
# ============================================================================

@mcp.tool()
def enhance_tarot_prompt(
    intent: str,
    card_name: str = "",
    tradition: str = "",
    intensity: float = 0.7,
) -> str:
    """
    Full pipeline: intent + optional card + tradition → structured enhancement data.

    Layer 3: Provides structured data for Claude synthesis (~100-200 tokens).

    Args:
        intent: Natural language description of desired aesthetic
        card_name: Optional specific card to anchor the enhancement
        tradition: Optional deck tradition (marseille, rider_waite_smith, thoth, contemporary)
        intensity: Enhancement intensity 0.0-1.0 (default 0.7)

    Returns complete structured data including coordinates, compositional
    geometry, visual vocabulary, optical properties, and color associations
    for Claude to synthesize into a final image generation prompt.
    """
    result = {
        "intent": intent,
        "intensity": intensity,
        "parameter_names": TAROT_PARAMETER_NAMES,
    }

    # Card-specific path
    if card_name:
        card = _find_card(card_name)
        if card is None:
            return json.dumps({"error": f"Card not found: '{card_name}'"})

        coords = dict(card["coordinates"])
        if tradition:
            coords = _apply_tradition(coords, tradition)

        vtype_id = card["primary_visual_type"]
        vtype = TAROT_VISUAL_TYPES.get(vtype_id, {})

        result["source"] = "card_lookup"
        result["card"] = {
            "name": card["name"],
            "number": card["number"],
            "arcana": card["arcana"],
            "compositional_geometry": card["compositional_geometry"],
        }
        if "suit" in card:
            result["card"]["suit"] = card["suit"]
        if "element" in card:
            result["card"]["element"] = card["element"]

        result["coordinates"] = {k: round(v, 4) for k, v in coords.items()}
        result["visual_type"] = vtype_id
        result["keywords"] = vtype.get("keywords", [])
        result["optical"] = vtype.get("optical", {})
        result["color_associations"] = vtype.get("color_associations", [])

    # Intent-based path
    else:
        tokens = set(intent.lower().split())
        best_score, best_vid = 0, None
        for vid, vdata in TAROT_VISUAL_TYPES.items():
            score = sum(1 for t in tokens if t in " ".join(vdata["keywords"]).lower())
            score += sum(0.5 for t in tokens if t in " ".join(vdata.get("color_associations", [])).lower())
            if score > best_score:
                best_score, best_vid = score, vid

        if best_vid:
            vtype = TAROT_VISUAL_TYPES[best_vid]
            coords = dict(vtype["center"])
            if tradition:
                coords = _apply_tradition(coords, tradition)

            result["source"] = "intent_decomposition"
            result["coordinates"] = {k: round(v, 4) for k, v in coords.items()}
            result["visual_type"] = best_vid
            result["match_score"] = best_score
            result["keywords"] = vtype["keywords"]
            result["optical"] = vtype["optical"]
            result["color_associations"] = vtype["color_associations"]
        else:
            result["source"] = "default"
            result["coordinates"] = TAROT_CANONICAL_STATES["narrative_tableau"]
            result["note"] = "No keyword matches — using narrative_tableau default"

    if tradition:
        result["tradition"] = tradition
        result["tradition_description"] = DECK_TRADITIONS[tradition]["description"]

    # Vocabulary extraction
    density_idx = min(4, int(result.get("coordinates", {}).get("symbolic_density", 0.5) * 5))
    result["vocabulary"] = {
        "density": TAROT_VISUAL_VOCABULARY["symbolic_density_spectrum"][density_idx],
    }

    return json.dumps(result, indent=2)


# ============================================================================
# Entry Point
# ============================================================================

if __name__ == "__main__":
    mcp.run()
