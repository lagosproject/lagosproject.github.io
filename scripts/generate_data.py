import json

REPOS_META = [
    {
        "id": "ps-analyzer",
        "name": "ps-analyzer",
        "title": "PS Analyzer",
        "category": "bioinformatics",
        "featured": True,
        "language": "TypeScript",
        "frameworks": ["Angular", "Tauri", "FastAPI", "Rust"],
        "stars": 2,
        "topics": ["bioinformatics", "genomics", "sanger-sequencing", "variant-calling", "clinical-genomics", "vep", "ab1", "tauri"],
        "github": "https://github.com/lagosproject/ps-analyzer",
        "liveDemo": "",
        "playStore": "",
        "paperUrl": "",
        "desc": {
            "en": "Comprehensive Sanger sequence analysis and clinical reporting tool. Identifies SNVs and Indels precisely while keeping genetic data secure locally.",
            "es": "Herramienta integral de análisis de secuenciación Sanger e informes clínicos. Identifica SNVs e Indels con precisión manteniendo los datos genéticos seguros en local.",
            "fr": "Outil complet d'analyse de séquençage Sanger et de rapports cliniques. Identifie avec précision les SNV et Indels tout en garantissant la sécurité des données génétiques en local."
        }
    },
    {
        "id": "bio-engine",
        "name": "bio-engine",
        "title": "Bio-Engine Sidecar",
        "category": "bioinformatics",
        "featured": True,
        "language": "Python",
        "frameworks": ["FastAPI", "Tracy", "VEP", "Python"],
        "stars": 2,
        "topics": ["bioinformatics", "computational-biology", "tracy", "variant-annotation", "vep", "fastapi", "sanger-sequencing"],
        "github": "https://github.com/lagosproject/bio-engine",
        "liveDemo": "",
        "playStore": "",
        "paperUrl": "",
        "desc": {
            "en": "Local API-based biological computational engine that uses Tracy for chromatogram sequence alignment and VEP for variant annotation.",
            "es": "Motor biológico computacional basado en API local que utiliza Tracy para el alineamiento de cromatogramas y VEP para la anotación de variantes.",
            "fr": "Moteur informatique biologique local basé sur API utilisant Tracy pour l'alignement de séquences et VEP pour l'annotation des variants."
        }
    },
    {
        "id": "DNAEmbeddings",
        "name": "DNAEmbeddings",
        "title": "ALPHAGenome UMAP Explorer",
        "category": "bioinformatics",
        "featured": True,
        "language": "HTML",
        "frameworks": ["JavaScript", "Canvas", "UMAP"],
        "stars": 2,
        "topics": ["alphagenome", "bioinformatics", "umap-visualization", "genomics", "latent-space"],
        "github": "https://github.com/lagosproject/DNAEmbeddings",
        "liveDemo": "https://lagosproject.github.io/DNAEmbeddings/",
        "playStore": "",
        "paperUrl": "",
        "desc": {
            "en": "Interactive browser-based 2D UMAP projection visualizing ALPHAGenome DNA foundation model embeddings across the human genome (hg38).",
            "es": "Proyección interactiva UMAP en 2D en el navegador que visualiza los embeddings del modelo fundacional de ADN ALPHAGenome en el genoma humano (hg38).",
            "fr": "Projection UMAP 2D interactive sur navigateur visualisant les plongements du modèle de fondation d'ADN ALPHAGenome sur le génome humain (hg38)."
        }
    },
    {
        "id": "paven",
        "name": "paven",
        "title": "PAVEN Neural Video Coding",
        "category": "ai-vision",
        "featured": True,
        "language": "Python",
        "frameworks": ["PyTorch", "VVC / H.266", "VTM"],
        "stars": 0,
        "topics": ["computer-vision", "deep-learning", "saliency-detection", "vvc", "h266", "video-compression", "perceptual-video-coding"],
        "github": "https://github.com/lagosproject/paven",
        "liveDemo": "",
        "playStore": "",
        "paperUrl": "https://doi.org/10.1016/j.engappai.2025.111664",
        "desc": {
            "en": "A Perceptual Algorithm for Versatile video Encoding using Neural networks (Elsevier EAAI 2025). AI visual saliency & Delta-QP generation for VVC/H.266.",
            "es": "Algoritmo perceptivo para codificación de vídeo versátil mediante redes neuronales (Elsevier EAAI 2025). Saliencia visual con IA y modulación Delta-QP para VVC/H.266.",
            "fr": "Algorithme perceptuel pour le codage vidéo polyvalent utilisant des réseaux neuronaux (Elsevier EAAI 2025). Saillance visuelle IA et modulation Delta-QP pour VVC/H.266."
        },
        "hfModel": "https://huggingface.co/lagosproject/paven",
    },
    {
        "id": "StockTaggerIA",
        "name": "StockTaggerIA",
        "title": "StockTaggerIA",
        "category": "ai-vision",
        "featured": True,
        "language": "Go",
        "frameworks": ["Golang", "Gemini Vision AI", "ExifTool"],
        "stars": 1,
        "topics": ["ai-vision", "stock-photography", "gemini-api", "lightroom-classic", "iptc", "xmp", "exif", "seo-optimization"],
        "github": "https://github.com/lagosproject/StockTaggerIA",
        "liveDemo": "",
        "playStore": "",
        "paperUrl": "",
        "desc": {
            "en": "AI-powered stock photography SEO metadata & auto-tagging tool for Lightroom Classic, Unsplash, Pexels & Pixabay via Google Gemini Vision AI.",
            "es": "Herramienta de metadatos SEO y autoetiquetado con IA para fotografía de stock compatible con Lightroom Classic, Unsplash, Pexels y Pixabay mediante Google Gemini Vision.",
            "fr": "Outil d'étiquetage automatique et de métadonnées SEO pour la photographie de stock compatible Lightroom Classic, Unsplash, Pexels et Pixabay via Google Gemini Vision."
        }
    },
    {
        "id": "ImageLabelIA",
        "name": "ImageLabelIA",
        "title": "Image Label IA",
        "category": "ai-vision",
        "featured": True,
        "language": "TypeScript",
        "frameworks": ["Tauri", "Angular", "ONNX", "Rust"],
        "stars": 1,
        "topics": ["image-classification", "vision-transformers", "detr", "photography", "ai-for-photographers", "tauri"],
        "github": "https://github.com/lagosproject/ImageLabelIA",
        "liveDemo": "",
        "playStore": "",
        "paperUrl": "",
        "desc": {
            "en": "Offline desktop AI image tagger for photographers. Runs ONNX ViT/DETR models locally via Tauri + Angular without cloud uploads, saving directly to IPTC/XMP.",
            "es": "Etiquetador de imágenes con IA local y sin conexión para fotógrafos. Ejecuta modelos ONNX ViT/DETR mediante Tauri + Angular escribiendo metadatos IPTC/XMP.",
            "fr": "Outil de balisage d'images IA de bureau hors ligne pour photographes. Exécute des modèles ONNX ViT/DETR localement via Tauri + Angular sans cloud, enregistrant en IPTC/XMP."
        }
    },
    {
        "id": "FaceFusion",
        "name": "FaceFusion",
        "title": "FaceFusion for Synology",
        "category": "ai-vision",
        "featured": False,
        "language": "Python",
        "frameworks": ["InsightFace", "Docker", "React", "Python"],
        "stars": 0,
        "topics": ["face-recognition", "insightface", "nas", "synology-photos", "self-hosted", "photo-management"],
        "github": "https://github.com/lagosproject/FaceFusion",
        "liveDemo": "",
        "playStore": "",
        "paperUrl": "",
        "desc": {
            "en": "Self-hosted facial clustering and merging tool for Synology Photos. Uses InsightFace deep embeddings via NAS Docker container to merge duplicate identities.",
            "es": "Herramienta autoalojada de agrupación y fusión facial para Synology Photos. Usa embeddings InsightFace vía contenedor Docker en NAS para unir identidades duplicadas.",
            "fr": "Outil auto-hébergé de détection et fusion de visages pour Synology Photos. Utilise InsightFace via conteneur Docker NAS pour fusionner les identités en double."
        }
    },
    {
        "id": "koya-launcher",
        "name": "koya-launcher",
        "title": "Koya Launcher",
        "category": "android-mobile",
        "featured": True,
        "language": "Kotlin",
        "frameworks": ["Jetpack Compose", "Android SDK"],
        "stars": 1,
        "topics": ["android", "launcher", "minimalist", "focus", "kotlin", "jetpack-compose"],
        "github": "https://github.com/lagosproject/koya-launcher",
        "liveDemo": "",
        "playStore": "https://play.google.com/store/apps/details?id=com.lagosproject.koya",
        "paperUrl": "",
        "desc": {
            "en": "A minimalist Android home launcher designed to reduce digital distractions. Strips down your phone screen to essentials while preserving one key widget.",
            "es": "Un launcher minimalista para Android diseñado para reducir las distracciones digitales. Simplifica tu pantalla a lo esencial manteniendo un widget clave.",
            "fr": "Un lanceur Android minimaliste conçu pour réduire les distractions numériques. Épuration totale de l'écran d'accueil tout en conservant un widget essentiel."
        }
    },
    {
        "id": "BeRealRecap",
        "name": "BeRealRecap",
        "title": "BeReal Recap",
        "category": "android-mobile",
        "featured": False,
        "language": "Kotlin",
        "frameworks": ["Jetpack Compose", "MediaCodec", "Android"],
        "stars": 1,
        "topics": ["android", "automation", "bereal", "instagram-reels", "mediacodec", "video-generator", "reels"],
        "github": "https://github.com/lagosproject/BeRealRecap",
        "liveDemo": "",
        "playStore": "",
        "paperUrl": "",
        "desc": {
            "en": "Automated monthly BeReal recap video generator for Instagram Reels using hardware MediaCodec video encoding and Jetpack Compose on Android.",
            "es": "Generador automatizado de vídeos recopilatorios mensuales de BeReal para Instagram Reels utilizando MediaCodec por hardware y Jetpack Compose en Android.",
            "fr": "Générateur automatisé de vidéos récapitulatives mensuelles BeReal pour Instagram Reels utilisant l'encodage matériel MediaCodec et Jetpack Compose sur Android."
        }
    },
    {
        "id": "Licha",
        "name": "Licha",
        "title": "Licha (Twitch Chat TTS)",
        "category": "android-mobile",
        "featured": False,
        "language": "Kotlin",
        "frameworks": ["Jetpack Compose", "TTS", "WebSockets"],
        "stars": 0,
        "topics": ["tts", "twitch", "android", "text-to-speech", "twitch-chat", "websockets", "accessibility"],
        "github": "https://github.com/lagosproject/Licha",
        "liveDemo": "",
        "playStore": "https://play.google.com/store/apps/details?id=com.LakesCorp.TwitchChatTTS",
        "paperUrl": "",
        "desc": {
            "en": "A modern Android application built with Jetpack Compose and Text-to-Speech (TTS) to read Twitch chat messages aloud in real time for streamers and gamers.",
            "es": "Aplicación moderna para Android con Jetpack Compose y Text-to-Speech (TTS) para leer en voz alta los mensajes del chat de Twitch en tiempo real.",
            "fr": "Application Android moderne développée avec Jetpack Compose et synthèse vocale (TTS) pour lire le chat Twitch à voix haute en temps réel."
        }
    },
    {
        "id": "EasyNavigator",
        "name": "EasyNavigator",
        "title": "Easy Navigator",
        "category": "android-mobile",
        "featured": False,
        "language": "Kotlin",
        "frameworks": ["Jetpack Compose", "Material 3", "Android WebView"],
        "stars": 1,
        "topics": ["android", "browser", "ephemeral-browser", "privacy", "qr-code", "voice-search"],
        "github": "https://github.com/lagosproject/EasyNavigator",
        "liveDemo": "",
        "playStore": "https://play.google.com/store/apps/details?id=appinventor.ai_grmapal2.Navegator",
        "paperUrl": "",
        "desc": {
            "en": "Fast, lightweight, and strictly ephemeral web browser for Android. Features permanent incognito mode, instant session wipe, QR scanner, and voice search.",
            "es": "Navegador web rápido, ligero y estrictamente efímero para Android. Modo incógnito permanente, borrado instantáneo de sesión, escáner QR y búsqueda por voz.",
            "fr": "Navigateur Web rapide, léger et strictement éphémère pour Android. Navigation privée permanente, effacement instantané de session, scanner QR et recherche vocale."
        }
    },
    {
        "id": "Pandereta",
        "name": "Pandereta",
        "title": "Pandereta (Virtual Tambourine)",
        "category": "android-mobile",
        "featured": False,
        "language": "Kotlin",
        "frameworks": ["Jetpack Compose", "SoundPool", "Motion Sensors"],
        "stars": 0,
        "topics": ["android", "clean-architecture", "tambourine", "jetpack-compose", "motion-sensors", "soundpool"],
        "github": "https://github.com/lagosproject/Pandereta",
        "liveDemo": "",
        "playStore": "https://play.google.com/store/apps/details?id=appinventor.ai_grmapal2.pandereta",
        "paperUrl": "",
        "desc": {
            "en": "Ultra-low-latency virtual tambourine app for Android built with Jetpack Compose and hardware accelerometer sensors for realistic physical percussion.",
            "es": "Pandereta virtual de latencia ultra baja para Android con Jetpack Compose y sensores de acelerómetro para percusión física realista.",
            "fr": "Tambourin virtuel ultra-faible latence pour Android conçu avec Jetpack Compose et accéléromètre pour des percussions physiques réalistes."
        }
    },
    {
        "id": "TwisterRoulette",
        "name": "TwisterRoulette",
        "title": "Twister Roulette",
        "category": "android-mobile",
        "featured": False,
        "language": "Kotlin",
        "frameworks": ["Jetpack Compose", "Android TTS", "Speech Recognition"],
        "stars": 0,
        "topics": ["android", "jetpack-compose", "party-game", "roulette", "text-to-speech", "twister"],
        "github": "https://github.com/lagosproject/TwisterRoulette",
        "liveDemo": "",
        "playStore": "https://play.google.com/store/apps/details?id=com.lakescorp.twisterroulette",
        "paperUrl": "",
        "desc": {
            "en": "Native Android Twister spinner app replacing physical roulette with offline TTS audio announcements, voice command triggers, and neon Compose UI.",
            "es": "Ruleta digital para Twister en Android con anuncios de audio TTS sin conexión, control por voz y una interfaz neón con Jetpack Compose.",
            "fr": "Roulette numérique pour jeu Twister sous Android avec annonces audio TTS hors ligne, commandes vocales et interface néon Jetpack Compose."
        }
    },
    {
        "id": "InkAndEcho",
        "name": "InkAndEcho",
        "title": "Ink & Echo",
        "category": "android-mobile",
        "featured": False,
        "language": "Kotlin",
        "frameworks": ["Jetpack Compose", "Skeuomorphic UI"],
        "stars": 0,
        "topics": ["android", "cooperative-game", "exquisite-corpse", "jetpack-compose", "storytelling"],
        "github": "https://github.com/lagosproject/InkAndEcho",
        "liveDemo": "",
        "playStore": "https://play.google.com/store/apps/details?id=com.LakesCorp.FunCoStory",
        "paperUrl": "",
        "desc": {
            "en": "Skeuomorphic cooperative storytelling game for Android based on Exquisite Corpse. Write manuscripts together by seeing only the last words of the previous writer.",
            "es": "Juego cooperativo de narración para Android basado en el Cadáver Exquisito. Escribe manuscritos en grupo leyendo solo las últimas palabras del autor anterior.",
            "fr": "Jeu de narration coopérative pour Android inspiré du Cadavre Exquis. Rédigez un manuscrit à plusieurs en lisant uniquement les derniers mots de l'auteur précédent."
        }
    },
    {
        "id": "Dictation",
        "name": "Dictation",
        "title": "Dictation Speech-to-Text",
        "category": "android-mobile",
        "featured": False,
        "language": "Dart",
        "frameworks": ["Flutter", "Speech-to-Text API"],
        "stars": 1,
        "topics": ["flutter", "speech-to-text", "transcription", "voice-recognition", "dictation"],
        "github": "https://github.com/lagosproject/Dictation",
        "liveDemo": "",
        "playStore": "https://play.google.com/store/apps/details?id=appinventor.ai_techapapfap_app.Speechtotext&hl=es",
        "paperUrl": "",
        "desc": {
            "en": "Cross-platform Flutter application to transcribe voice in real-time with speech-to-text, supporting direct sharing and document export.",
            "es": "Aplicación Flutter multiplataforma para transcribir voz a texto en tiempo real, permitiendo exportación de notas y compartir documentos.",
            "fr": "Application Flutter multiplateforme pour transcrire la voix en temps réel avec reconnaissance vocale, export de fichiers et partage direct."
        }
    },
    {
        "id": "nodeboard",
        "name": "nodeboard",
        "title": "NodeBoard (TTRPG Console)",
        "category": "web-games",
        "featured": True,
        "language": "TypeScript",
        "frameworks": ["React 19", "TailwindCSS", "Vite", "TypeScript"],
        "stars": 0,
        "topics": ["tabletop-rpg", "vtt", "virtual-tabletop", "game-master", "local-first", "react19", "ttrpg", "combat-tracker"],
        "github": "https://github.com/lagosproject/nodeboard",
        "liveDemo": "",
        "playStore": "",
        "paperUrl": "",
        "desc": {
            "en": "High-velocity, local-first narrative & tactical command console for tabletop RPG Game Masters. Features HP-less combat, interactive relational web, dynamic rules, and mobile player portal.",
            "es": "Consola táctica y narrativa local-first para directores de rol (Game Masters). Combate sin puntos de vida, red relacional interactiva, motor de reglas dinámico y portal móvil para jugadores.",
            "fr": "Console narrative et tactique locale pour maîtres de jeu de rôle (JdR/TTRPG). Combat narratif, réseau relationnel interactif, moteur de règles et portail mobile."
        }
    },
    {
        "id": "Password-System-for-Scape-Rooms",
        "name": "Password-System-for-Scape-Rooms",
        "title": "Escape Room Terminal",
        "category": "web-games",
        "featured": True,
        "language": "JavaScript",
        "frameworks": ["Vanilla JS", "Vite", "Web Audio"],
        "stars": 1,
        "topics": ["scaperoom", "escape-room", "cyberpunk", "countdown-timer", "game-ui", "offline-app", "vite"],
        "github": "https://github.com/lagosproject/Password-System-for-Scape-Rooms",
        "liveDemo": "https://lagosproject.github.io/Password-System-for-Scape-Rooms",
        "playStore": "",
        "paperUrl": "",
        "desc": {
            "en": "Cyberpunk escape room password authorization terminal & countdown console — runs fully offline in any modern browser. Built with Vanilla JS and Vite.",
            "es": "Terminal de autorización con contraseña y temporizador cyberpunk para salas de escape — funciona completamente sin conexión en cualquier navegador web.",
            "fr": "Terminal d'autorisation par mot de passe et compte à rebours cyberpunk pour escape game — fonctionne totalement hors ligne dans n'importe quel navigateur."
        }
    },
    {
        "id": "singchronized",
        "name": "singchronized",
        "title": "SingChronized AI Karaoke",
        "category": "web-games",
        "featured": True,
        "language": "JavaScript",
        "frameworks": ["Demucs", "Whisper", "React", "Tauri", "Python"],
        "stars": 3,
        "topics": ["karaoke", "demucs", "whisper", "audio-separation", "tauri", "fastapi", "react"],
        "github": "https://github.com/lagosproject/singchronized",
        "liveDemo": "",
        "playStore": "",
        "paperUrl": "",
        "desc": {
            "en": "AI-powered karaoke app: uses Demucs for stem separation and Faster-Whisper for lyric alignment. Routes guide vocals to singer headphones and instrumental to venue speakers.",
            "es": "App de karaoke con IA: separa pistas con Demucs y sincroniza letras con Whisper. Envía la voz guía a los auriculares del cantante y la pista instrumental a los altavoces.",
            "fr": "Application de karaoké propulsée par l'IA : séparation vocale avec Demucs et synchronisation des paroles avec Whisper, routant le chant aux écouteurs et l'instrumental aux enceintes."
        }
    },
    {
        "id": "ArtistCollabMap",
        "name": "ArtistCollabMap",
        "title": "Artist Collab Map",
        "category": "web-games",
        "featured": False,
        "language": "Python",
        "frameworks": ["Dash", "Flask", "Spotify API", "NetworkX"],
        "stars": 3,
        "topics": ["spotify-api", "network-graph", "data-visualization", "flask", "music", "python"],
        "github": "https://github.com/lagosproject/ArtistCollabMap",
        "liveDemo": "",
        "playStore": "",
        "paperUrl": "",
        "desc": {
            "en": "Interactive network graph visualization mapping musical artist collaborations using the Spotify Web API with Plotly Dash and Flask.",
            "es": "Visualización interactiva en grafo de red que mapea colaboraciones entre artistas musicales utilizando la API de Spotify con Dash y Flask.",
            "fr": "Visualisation interactive sous forme de graphe de réseau cartographiant les collaborations musicales grâce à l'API Spotify avec Dash et Flask."
        }
    },
    {
        "id": "Ticket-bot-discord",
        "name": "Ticket-bot-discord",
        "title": "Ticket Bot Discord",
        "category": "tools-utilities",
        "featured": False,
        "language": "Python",
        "frameworks": ["discord.py", "AsyncIO"],
        "stars": 11,
        "topics": ["discord-bot", "ticket-bot-discord", "support-system", "discord-py"],
        "github": "https://github.com/lagosproject/Ticket-bot-discord",
        "liveDemo": "",
        "playStore": "",
        "paperUrl": "",
        "desc": {
            "en": "Reactive ticket support bot for Discord communities utilizing message reactions and automated private channel provisioning.",
            "es": "Bot de soporte mediante tickets reactivo para comunidades de Discord con apertura automática de canales privados.",
            "fr": "Bot de support par tickets réactif pour communautés Discord utilisant les réactions aux messages et la création automatique de canaux privés."
        }
    },
    {
        "id": "Meme-bot-Discord",
        "name": "Meme-bot-Discord",
        "title": "Meme Bot Discord",
        "category": "tools-utilities",
        "featured": False,
        "language": "Python",
        "frameworks": ["discord.py", "Web Scraping"],
        "stars": 1,
        "topics": ["discord-bot", "memes", "python", "discord-py"],
        "github": "https://github.com/lagosproject/Meme-bot-Discord",
        "liveDemo": "",
        "playStore": "",
        "paperUrl": "",
        "desc": {
            "en": "Discord bot that delivers curated Spanish community memes to servers by parsing trending content from memedroid.com.",
            "es": "Bot de Discord que envía memes a tu servidor extrayendo contenido de tendencia de memedroid.com.",
            "fr": "Bot Discord distribuant des mèmes communautaires sur votre serveur en analysant le contenu tendance de memedroid.com."
        }
    },
    {
        "id": "Strings-xml-Androidstrudio-Translator",
        "name": "Strings-xml-Androidstrudio-Translator",
        "title": "Android Strings.xml Translator",
        "category": "tools-utilities",
        "featured": False,
        "language": "Java",
        "frameworks": ["Java", "XML Parser"],
        "stars": 3,
        "topics": ["android", "localization", "xml", "translation-tool"],
        "github": "https://github.com/lagosproject/Strings-xml-Androidstrudio-Translator",
        "liveDemo": "",
        "playStore": "",
        "paperUrl": "",
        "desc": {
            "en": "Automated CLI program to translate Android Studio strings.xml resource files into multiple international languages.",
            "es": "Programa CLI para traducir automáticamente archivos de recursos strings.xml de Android Studio a múltiples idiomas.",
            "fr": "Programme CLI pour traduire automatiquement les fichiers de ressources strings.xml d'Android Studio en plusieurs langues."
        }
    },
    {
        "id": "MultipleTranslationTool",
        "name": "MultipleTranslationTool",
        "title": "Multiple Translation Tool",
        "category": "tools-utilities",
        "featured": False,
        "language": "Java",
        "frameworks": ["Java", "CSV", "XML"],
        "stars": 1,
        "topics": ["translations", "csv", "xml", "batch-translation"],
        "github": "https://github.com/lagosproject/MultipleTranslationTool",
        "liveDemo": "",
        "playStore": "",
        "paperUrl": "",
        "desc": {
            "en": "Desktop batch translation tool to parse and translate XML, CSV, and plain TXT files into target foreign languages.",
            "es": "Herramienta de traducción por lotes para procesar y traducir archivos XML, CSV y TXT a diferentes idiomas.",
            "fr": "Outil de traduction par lots pour analyser et traduire des fichiers XML, CSV et TXT dans plusieurs langues."
        }
    },
    {
        "id": "inventory",
        "name": "inventory",
        "title": "Inventory Tracker",
        "category": "android-mobile",
        "featured": False,
        "language": "Dart",
        "frameworks": ["Flutter"],
        "stars": 0,
        "topics": ["flutter", "mobile-app", "inventory"],
        "github": "https://github.com/lagosproject/inventory",
        "liveDemo": "",
        "playStore": "",
        "paperUrl": "",
        "desc": {
            "en": "Flutter-based mobile app for managing personal belongings, categorized inventory logs, and home storage tracking.",
            "es": "Aplicación móvil en Flutter para gestionar pertenencias personales, inventario por categorías y organización doméstica.",
            "fr": "Application mobile Flutter pour gérer les objets personnels, l'inventaire classé et le rangement domestique."
        }
    },
    {
        "id": "lagosproject",
        "name": "lagosproject",
        "title": "GitHub Profile System",
        "category": "tools-utilities",
        "featured": False,
        "language": "Markdown",
        "frameworks": ["GitHub Actions", "Markdown"],
        "stars": 0,
        "topics": ["github-profile", "portfolio"],
        "github": "https://github.com/lagosproject/lagosproject",
        "liveDemo": "https://github.com/lagosproject",
        "playStore": "",
        "paperUrl": "",
        "desc": {
            "en": "Personal GitHub profile configuration repository showcasing bio, tech stack, and contribution stats for Pablo Fernández Lagos.",
            "es": "Repositorio de perfil de GitHub con biografía, tecnologías utilizadas y estadísticas de contribución de Pablo Fernández Lagos.",
            "fr": "Dépôt de profil GitHub personnel présentant la biographie, la pile technique et les statistiques de Pablo Fernández Lagos."
        }
    },
    {
        "id": "lagosproject.github.io",
        "name": "lagosproject.github.io",
        "title": "LagosProject Digital Laboratory",
        "category": "tools-utilities",
        "featured": False,
        "language": "HTML",
        "frameworks": ["HTML5", "CSS3", "JavaScript"],
        "stars": 0,
        "topics": ["portfolio", "github-pages", "seo", "bioinformatics", "static-site"],
        "github": "https://github.com/lagosproject/lagosproject.github.io",
        "liveDemo": "https://lagosproject.github.io",
        "playStore": "",
        "paperUrl": "",
        "desc": {
            "en": "Source code and assets of the official LagosProject digital laboratory and showcase website.",
            "es": "Código fuente y recursos del laboratorio digital y sitio web oficial de LagosProject.",
            "fr": "Code source et ressources du laboratoire numérique et site officiel de LagosProject."
        }
    },
    {
        "id": "chordslots",
        "name": "chordslots",
        "title": "ChordSlots",
        "category": "web-games",
        "featured": True,
        "language": "C++",
        "frameworks": ["JUCE", "VST3", "MIDI"],
        "stars": 0,
        "topics": ["audio-plugin", "chord-progression", "generative-music", "juce", "midi", "music-production", "music-theory", "vst3"],
        "github": "https://github.com/lagosproject/chordslots",
        "liveDemo": "https://lagosproject.github.io/chordslots/",
        "playStore": "",
        "paperUrl": "",
        "desc": {
            "en": "Generate MIDI chord progressions, harmonize melodies and export editable MIDI with this Windows VST3 plugin.",
            "es": "Genera progresiones de acordes MIDI, armoniza melodías y exporta MIDI editable con este plugin VST3 para Windows.",
            "fr": "Générez des suites d’accords MIDI, harmonisez des mélodies et exportez du MIDI modifiable avec ce plug-in VST3 pour Windows."
        }
    },
    {
        "id": "Asterisc",
        "name": "Asterisc",
        "title": "Asterisc",
        "category": "tools-utilities",
        "featured": False,
        "language": "Python",
        "frameworks": [],
        "stars": 0,
        "topics": [],
        "github": "https://github.com/lagosproject/Asterisc",
        "liveDemo": "",
        "playStore": "",
        "paperUrl": "",
        "desc": {
            "en": "Archived Discord bot for music, tickets and server management.",
            "es": "Bot archivado de Discord para música, tickets y gestión de servidores.",
            "fr": "Bot Discord archivé pour la musique, les tickets et la gestion des serveurs."
        }
    },
    {
        "id": "EyeSleep",
        "name": "EyeSleep",
        "title": "EyeSleep",
        "category": "tools-utilities",
        "featured": False,
        "language": "C++",
        "frameworks": ["SDL2"],
        "stars": 0,
        "topics": ["break-timer", "cpp", "desktop-app", "eye-care", "health-utility", "sdl2", "win32-api", "windows"],
        "github": "https://github.com/lagosproject/EyeSleep",
        "liveDemo": "",
        "playStore": "",
        "paperUrl": "",
        "desc": {
            "en": "Desktop timer with audio reminders for screen breaks.",
            "es": "Temporizador de escritorio con avisos sonoros para hacer pausas de pantalla.",
            "fr": "Minuteur de bureau avec rappels sonores pour faire des pauses loin de l’écran."
        }
    },
    {
        "id": "InternetDownloadingAdventure",
        "name": "InternetDownloadingAdventure",
        "title": "Internet Downloading Adventure",
        "category": "web-games",
        "featured": False,
        "language": "Processing",
        "frameworks": ["Processing"],
        "stars": 0,
        "topics": ["game", "itch-io", "java", "processing", "puzzle-game", "retro-gaming"],
        "github": "https://github.com/lagosproject/InternetDownloadingAdventure",
        "liveDemo": "",
        "playStore": "",
        "paperUrl": "",
        "desc": {
            "en": "Satirical puzzle game set on a retro desktop.",
            "es": "Juego satírico de puzles ambientado en un escritorio retro.",
            "fr": "Jeu satirique d’énigmes dans un bureau rétro."
        }
    },
    {
        "id": "LatinMusicClassifier",
        "name": "LatinMusicClassifier",
        "title": "Latin Music Classifier",
        "category": "ai-vision",
        "featured": False,
        "language": "Jupyter Notebook",
        "frameworks": ["CLAP", "PyTorch"],
        "stars": 0,
        "topics": ["audio-classification", "clap-embeddings", "ensemble-learning", "latin-music", "machine-learning", "music-genre-classification", "pytorch", "spotify", "yt-dlp"],
        "github": "https://github.com/lagosproject/LatinMusicClassifier",
        "liveDemo": "",
        "playStore": "",
        "paperUrl": "",
        "desc": {
            "en": "Latin music genre classification using CLAP embeddings and ensemble learning.",
            "es": "Clasificación de géneros de música latina con embeddings de CLAP y modelos combinados.",
            "fr": "Classification des genres de musique latine avec des représentations CLAP et un ensemble de modèles."
        }
    },
    {
        "id": "MusicCore",
        "name": "MusicCore",
        "title": "MusicCore",
        "category": "tools-utilities",
        "featured": False,
        "language": "Python",
        "frameworks": ["Spotify Web API"],
        "stars": 0,
        "topics": ["audio-preview", "music", "playlist-management", "python", "spotify", "spotify-api", "spotipy"],
        "github": "https://github.com/lagosproject/MusicCore",
        "liveDemo": "",
        "playStore": "",
        "paperUrl": "",
        "desc": {
            "en": "Python toolkit for managing Spotify playlists and finding audio previews.",
            "es": "Biblioteca de Python para gestionar listas de Spotify y localizar previsualizaciones de audio.",
            "fr": "Bibliothèque Python pour gérer les playlists Spotify et retrouver les extraits audio."
        }
    },
    {
        "id": "MusicManager",
        "name": "MusicManager",
        "title": "MusicManager",
        "category": "tools-utilities",
        "featured": False,
        "language": "Python",
        "frameworks": ["Streamlit", "MusicCore"],
        "stars": 0,
        "topics": ["deduplication", "music-tools", "musiccore", "playlist-manager", "python", "spotify", "streamlit"],
        "github": "https://github.com/lagosproject/MusicManager",
        "liveDemo": "",
        "playStore": "",
        "paperUrl": "",
        "desc": {
            "en": "Merge and deduplicate Spotify playlists and sort them by genre.",
            "es": "Combina listas de Spotify, elimina duplicados y ordénalas por género.",
            "fr": "Fusionnez les playlists Spotify, supprimez les doublons et triez-les par genre."
        }
    },
    {
        "id": "Notes",
        "name": "Notes",
        "title": "Notes",
        "category": "android-mobile",
        "featured": False,
        "language": "Dart",
        "frameworks": ["Flutter", "Firebase"],
        "stars": 0,
        "topics": ["clean-architecture", "cloud-functions", "dart", "firebase", "firestore", "flutter", "mobile-app", "serverless"],
        "github": "https://github.com/lagosproject/Notes",
        "liveDemo": "",
        "playStore": "",
        "paperUrl": "",
        "desc": {
            "en": "Note-taking app built with Flutter and Firebase.",
            "es": "Aplicación de notas con Flutter y Firebase.",
            "fr": "Application de prise de notes avec Flutter et Firebase."
        }
    }
]

with open('data/repositories.json', 'w', encoding='utf-8') as f:
    json.dump(REPOS_META, f, indent=2, ensure_ascii=False)

print(f"Generated data/repositories.json with {len(REPOS_META)} repositories.")
