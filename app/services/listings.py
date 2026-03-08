"""Mock listing data and deep-link generation for French rental sites."""

from urllib.parse import quote_plus
from app.schemas.schemas import Listing, DeepLink


def get_mock_listings() -> list[Listing]:
    """Return curated mock listings for Île-de-France suburbs and Paris."""
    return [
        Listing(
            id=1,
            title="Studio lumineux proche métro",
            city="Saint-Denis",
            price=580,
            surface=18,
            rooms=1,
            description="Joli studio rénové au 3e étage, à 5 min du métro Saint-Denis Université (ligne 13). Cuisine équipée, salle d'eau avec douche. Quartier calme, proche commerces.",
            image_url="https://images.unsplash.com/photo-1522708323590-d24dbb6b0267?w=600&h=400&fit=crop",
            source="Leboncoin",
            metro="Saint-Denis Université (L13)",
            tags=["studio", "meublé", "proche métro"],
            furnished=True,
        ),
        Listing(
            id=2,
            title="T2 rénové avec balcon",
            city="Montreuil",
            price=750,
            surface=35,
            rooms=2,
            description="Appartement 2 pièces entièrement rénové avec balcon donnant sur cour arborée. Parquet, double vitrage, cave. Proche métro Croix de Chavaux.",
            image_url="https://images.unsplash.com/photo-1560448204-e02f11c3d0e2?w=600&h=400&fit=crop",
            source="SeLoger",
            metro="Croix de Chavaux (L9)",
            tags=["T2", "balcon", "rénové"],
        ),
        Listing(
            id=3,
            title="Studio meublé étudiant",
            city="Ivry-sur-Seine",
            price=520,
            surface=15,
            rooms=1,
            description="Studio meublé idéal étudiant. Kitchenette, douche, WC. Résidence sécurisée avec digicode. Bus 132 à 2 min.",
            image_url="https://images.unsplash.com/photo-1502672260266-1c1ef2d93688?w=600&h=400&fit=crop",
            source="PAP",
            metro="Ivry (L7)",
            tags=["studio", "meublé", "étudiant"],
            furnished=True,
        ),
        Listing(
            id=4,
            title="T2 calme résidence récente",
            city="Créteil",
            price=700,
            surface=40,
            rooms=2,
            description="Bel appartement T2 dans résidence récente. Séjour lumineux, chambre séparée, cuisine aménagée. Place de parking en sous-sol. Proche Créteil Soleil.",
            image_url="https://images.unsplash.com/photo-1493809842364-78817add7ffb?w=600&h=400&fit=crop",
            source="Bien'ici",
            metro="Créteil Préfecture (L8)",
            tags=["T2", "parking", "résidence récente"],
        ),
        Listing(
            id=5,
            title="Grand studio avec mezzanine",
            city="Aubervilliers",
            price=620,
            surface=25,
            rooms=1,
            description="Studio atypique avec mezzanine, idéal pour jeune actif. Hauteur sous plafond 3m50, verrière. Quartier en pleine transformation, futur métro ligne 12.",
            image_url="https://images.unsplash.com/photo-1536376072261-38c75010e6c9?w=600&h=400&fit=crop",
            source="Leboncoin",
            metro="Aubervilliers (L12 — 2026)",
            tags=["studio", "mezzanine", "atypique"],
        ),
        Listing(
            id=6,
            title="T3 familial lumineux",
            city="Vitry-sur-Seine",
            price=800,
            surface=55,
            rooms=3,
            description="Appartement 3 pièces traversant, très lumineux. 2 chambres, séjour avec cuisine ouverte, salle de bains refaite. Cave et local vélo.",
            image_url="https://images.unsplash.com/photo-1484154218962-a197022b5858?w=600&h=400&fit=crop",
            source="SeLoger",
            metro="Vitry (L7 prolongée — 2026)",
            tags=["T3", "familial", "lumineux"],
        ),
        Listing(
            id=7,
            title="Chambre en colocation",
            city="Paris 19e",
            arrondissement="19e",
            price=480,
            surface=12,
            rooms=1,
            description="Chambre meublée dans colocation de 4 personnes. Appartement spacieux avec salon commun, cuisine équipée. Ambiance conviviale, quartier Buttes-Chaumont.",
            image_url="https://images.unsplash.com/photo-1513694203232-719a280e022f?w=600&h=400&fit=crop",
            source="LocService",
            metro="Botzaris (L7bis)",
            tags=["colocation", "meublé", "Paris"],
            furnished=True,
        ),
        Listing(
            id=8,
            title="Studio sous combles charme",
            city="Paris 20e",
            arrondissement="20e",
            price=650,
            surface=16,
            rooms=1,
            description="Charmant studio sous les toits au 6e étage sans ascenseur. Poutres apparentes, vue dégagée sur les toits de Paris. Quartier Ménilmontant.",
            image_url="https://images.unsplash.com/photo-1512917774080-9991f1c4c750?w=600&h=400&fit=crop",
            source="PAP",
            metro="Ménilmontant (L2)",
            tags=["studio", "charme", "Paris", "sans ascenseur"],
        ),
        Listing(
            id=9,
            title="T2 proche La Défense",
            city="Courbevoie",
            price=780,
            surface=32,
            rooms=2,
            description="Appartement T2 fonctionnel à 10 min à pied de La Défense. Idéal jeune cadre. Séjour, chambre, cuisine séparée. Immeuble années 70 bien entretenu.",
            image_url="https://images.unsplash.com/photo-1554995207-c18c203602cb?w=600&h=400&fit=crop",
            source="Leboncoin",
            metro="La Défense (RER A, L1, T2)",
            tags=["T2", "La Défense", "transport"],
        ),
        Listing(
            id=10,
            title="Studio neuf avec terrasse",
            city="Puteaux",
            price=720,
            surface=22,
            rooms=1,
            description="Studio neuf dans programme récent avec terrasse de 8m². Prestations haut de gamme, résidence avec gardien. Proche tramway T2.",
            image_url="https://images.unsplash.com/photo-1600585154340-be6161a56a0c?w=600&h=400&fit=crop",
            source="Bien'ici",
            metro="Puteaux (T2)",
            tags=["studio", "neuf", "terrasse"],
        ),
        Listing(
            id=11,
            title="T2 charmant centre-ville",
            city="Pantin",
            price=700,
            surface=33,
            rooms=2,
            description="T2 au cœur de Pantin, quartier en pleine effervescence. Parquet ancien, cheminée décorative. Proche canal de l'Ourcq et métro Hoche.",
            image_url="https://images.unsplash.com/photo-1600607687939-ce8a6c25118c?w=600&h=400&fit=crop",
            source="SeLoger",
            metro="Hoche (L5)",
            tags=["T2", "charme", "Pantin"],
        ),
        Listing(
            id=12,
            title="Studio fonctionnel proche RER",
            city="Noisy-le-Sec",
            price=500,
            surface=17,
            rooms=1,
            description="Studio propre et fonctionnel, à 3 min du RER E. Coin cuisine, salle d'eau. Idéal premier logement. Charges faibles.",
            image_url="https://images.unsplash.com/photo-1585128792020-803d29415281?w=600&h=400&fit=crop",
            source="Leboncoin",
            metro="Noisy-le-Sec (RER E)",
            tags=["studio", "RER", "petit budget"],
        ),
        Listing(
            id=13,
            title="T2 avec vue dégagée",
            city="Bobigny",
            price=620,
            surface=38,
            rooms=2,
            description="T2 au 8e étage avec vue panoramique. Séjour spacieux, chambre, cuisine aménagée. Résidence avec gardien. Métro Pablo Picasso à 5 min.",
            image_url="https://images.unsplash.com/photo-1600566753190-17f0baa2a6c3?w=600&h=400&fit=crop",
            source="PAP",
            metro="Pablo Picasso (L5)",
            tags=["T2", "vue", "8e étage"],
        ),
        Listing(
            id=14,
            title="Colocation ambiance start-up",
            city="Paris 11e",
            arrondissement="11e",
            price=550,
            surface=14,
            rooms=1,
            description="Chambre dans colocation moderne, ambiance start-up/coworking. Fibre, espace bureau partagé, rooftop. Quartier Oberkampf.",
            image_url="https://images.unsplash.com/photo-1600585154526-990dced4db0d?w=600&h=400&fit=crop",
            source="LocService",
            metro="Parmentier (L3)",
            tags=["colocation", "moderne", "Paris"],
            furnished=True,
        ),
        Listing(
            id=15,
            title="T2 rénové accès direct Paris",
            city="Le Pré-Saint-Gervais",
            price=690,
            surface=30,
            rooms=2,
            description="Charmant T2 rénové, aux portes de Paris. Parquet, cuisine ouverte. Commerces et marché en bas de l'immeuble. Métro Hoche à 8 min.",
            image_url="https://images.unsplash.com/photo-1600573472592-401b489a3cdc?w=600&h=400&fit=crop",
            source="Bien'ici",
            metro="Hoche (L5)",
            tags=["T2", "rénové", "aux portes de Paris"],
        ),
        Listing(
            id=16,
            title="Studio calme résidence gardée",
            city="Nanterre",
            price=560,
            surface=19,
            rooms=1,
            description="Studio au calme dans résidence gardée. Interphone, local vélo. RER A et université à proximité. Quartier résidentiel.",
            image_url="https://images.unsplash.com/photo-1600047509807-ba8f99d2cdde?w=600&h=400&fit=crop",
            source="Leboncoin",
            metro="Nanterre Université (RER A)",
            tags=["studio", "calme", "université"],
        ),
        Listing(
            id=17,
            title="T3 spacieux avec cave",
            city="Champigny-sur-Marne",
            price=790,
            surface=58,
            rooms=3,
            description="Grand T3 lumineux, 2 chambres, séjour double, cuisine séparée. Cave et place de stationnement. Proche bords de Marne.",
            image_url="https://images.unsplash.com/photo-1600596542815-ffad4c1539a9?w=600&h=400&fit=crop",
            source="SeLoger",
            metro="Champigny (RER A — 2026)",
            tags=["T3", "spacieux", "stationnement"],
        ),
        Listing(
            id=18,
            title="Studio meublé tout confort",
            city="Bagneux",
            price=600,
            surface=20,
            rooms=1,
            description="Studio meublé avec goût. Lit double, bureau, rangements. Cuisine équipée neuve. Métro ligne 4 prolongée à 5 min.",
            image_url="https://images.unsplash.com/photo-1600210492486-724fe5c67fb0?w=600&h=400&fit=crop",
            source="PAP",
            metro="Bagneux (L4 prolongée)",
            tags=["studio", "meublé", "L4"],
            furnished=True,
        ),
        Listing(
            id=19,
            title="Chambre chez l'habitant",
            city="Paris 13e",
            arrondissement="13e",
            price=420,
            surface=10,
            rooms=1,
            description="Chambre meublée chez l'habitant, dame retraitée. Accès cuisine et salle de bains partagés. Quartier calme, Butte-aux-Cailles.",
            image_url="https://images.unsplash.com/photo-1600607687644-aac4c3eac7f4?w=600&h=400&fit=crop",
            source="LocService",
            metro="Place d'Italie (L5, L6, L7)",
            tags=["chambre", "chez l'habitant", "Paris"],
            furnished=True,
        ),
        Listing(
            id=20,
            title="T2 dernier étage vue Seine",
            city="Alfortville",
            price=680,
            surface=36,
            rooms=2,
            description="T2 au dernier étage avec vue sur la Seine. Séjour lumineux, chambre avec placard. Balcon filant. RER D à 7 min.",
            image_url="https://images.unsplash.com/photo-1600566753086-00f18fb6b3ea?w=600&h=400&fit=crop",
            source="Bien'ici",
            metro="Maisons-Alfort Alfortville (RER D)",
            tags=["T2", "vue Seine", "dernier étage"],
        ),
        Listing(
            id=21,
            title="Studio standing La Défense",
            city="Courbevoie",
            price=750,
            surface=24,
            rooms=1,
            description="Studio haut standing dans tour résidentielle. Gardien, salle de sport, parking en option. Vue sur le quartier d'affaires.",
            image_url="https://images.unsplash.com/photo-1600585154363-67eb9e2e2099?w=600&h=400&fit=crop",
            source="SeLoger",
            metro="Esplanade de La Défense (L1)",
            tags=["studio", "standing", "La Défense"],
        ),
        Listing(
            id=22,
            title="T2 jardin partagé",
            city="Les Lilas",
            price=730,
            surface=34,
            rooms=2,
            description="T2 en rez-de-jardin avec accès à un jardin partagé. Ambiance village aux portes de Paris. Métro Mairie des Lilas.",
            image_url="https://images.unsplash.com/photo-1600607687920-4e2a09cf159d?w=600&h=400&fit=crop",
            source="Leboncoin",
            metro="Mairie des Lilas (L11)",
            tags=["T2", "jardin", "aux portes de Paris"],
        ),
        Listing(
            id=23,
            title="Studio rénové centre-ville",
            city="Saint-Ouen",
            price=590,
            surface=18,
            rooms=1,
            description="Studio entièrement rénové. Parquet, cuisine équipée, douche à l'italienne. Proche marché aux Puces et métro L14.",
            image_url="https://images.unsplash.com/photo-1600573472591-ee6b68d14c68?w=600&h=400&fit=crop",
            source="PAP",
            metro="Mairie de Saint-Ouen (L14)",
            tags=["studio", "rénové", "L14"],
        ),
        Listing(
            id=24,
            title="T2 idéal jeune couple",
            city="Villejuif",
            price=670,
            surface=37,
            rooms=2,
            description="T2 clair et fonctionnel. Séjour avec coin repas, chambre avec rangements. Immeuble propre et calme. Métro L7 à 4 min.",
            image_url="https://images.unsplash.com/photo-1600210491892-03d54c0aaf87?w=600&h=400&fit=crop",
            source="Leboncoin",
            metro="Villejuif Louis Aragon (L7)",
            tags=["T2", "jeune couple", "métro"],
        ),
        Listing(
            id=25,
            title="Grand studio avec parking",
            city="Clichy",
            price=680,
            surface=26,
            rooms=1,
            description="Studio spacieux avec place de parking. Résidence calme, interphones. Métro Mairie de Clichy L13 à 3 min. Idéal télétravail.",
            image_url="https://images.unsplash.com/photo-1600566753151-384129cf4e3e?w=600&h=400&fit=crop",
            source="Bien'ici",
            metro="Mairie de Clichy (L13)",
            tags=["studio", "parking", "télétravail"],
        ),
    ]


# -- City list for the search dropdown --

IDF_CITIES = [
    "Toutes les villes",
    "Paris 11e",
    "Paris 13e",
    "Paris 19e",
    "Paris 20e",
    "Alfortville",
    "Aubervilliers",
    "Bagneux",
    "Bobigny",
    "Champigny-sur-Marne",
    "Clichy",
    "Courbevoie",
    "Créteil",
    "Ivry-sur-Seine",
    "Le Pré-Saint-Gervais",
    "Les Lilas",
    "Montreuil",
    "Nanterre",
    "Noisy-le-Sec",
    "Pantin",
    "Puteaux",
    "Saint-Denis",
    "Saint-Ouen",
    "Villejuif",
    "Vitry-sur-Seine",
]


def generate_deep_links(
    city: str = "",
    max_price: int = 800,
    min_rooms: int = 1,
    min_surface: int = 0,
) -> list[DeepLink]:
    """Generate search deep links to real French rental sites."""

    # Normalize city for URL params
    city_param = quote_plus(city) if city and city != "Toutes les villes" else ""

    # -- Leboncoin --
    lbc_base = "https://www.leboncoin.fr/recherche?category=10&locations="
    lbc_location = city_param if city_param else "r_12"  # r_12 = Île-de-France
    lbc_url = (
        f"{lbc_base}{lbc_location}"
        f"&price=min-{max_price}"
        f"&rooms={min_rooms}-"
        f"&square=min-{min_surface}" if min_surface > 0 else f"{lbc_base}{lbc_location}&price=min-{max_price}&rooms={min_rooms}-"
    )

    # -- SeLoger --
    seloger_url = (
        f"https://www.seloger.com/list.htm?"
        f"types=1&projects=1"
        f"&price=NaN/{max_price}"
        f"&rooms={min_rooms}"
        f"&surface={min_surface}/NaN"
    )

    # -- Bien'ici --
    bienici_url = (
        f"https://www.bienici.com/recherche/location/"
        f"{city_param if city_param else 'ile-de-france'}"
        f"?prix-max={max_price}"
    )

    # -- PAP --
    pap_url = (
        f"https://www.pap.fr/annonce/location-appartement-"
        f"{city_param.lower() if city_param else 'ile-de-france'}"
        f"?prix-max={max_price}"
        f"&nb-pieces-min={min_rooms}"
    )

    return [
        DeepLink(
            site_name="Leboncoin",
            url=lbc_url,
            logo_emoji="🟠",
            color="bg-orange-500",
        ),
        DeepLink(
            site_name="SeLoger",
            url=seloger_url,
            logo_emoji="🔴",
            color="bg-red-500",
        ),
        DeepLink(
            site_name="Bien'ici",
            url=bienici_url,
            logo_emoji="🔵",
            color="bg-blue-500",
        ),
        DeepLink(
            site_name="PAP",
            url=pap_url,
            logo_emoji="🟣",
            color="bg-purple-500",
        ),
    ]
