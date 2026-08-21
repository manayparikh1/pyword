import json
import os
import random
import subprocess
import sys
import time
from datetime import date, datetime
import tkinter as tk

APP_NAME = "Wordify"
SAVE_PATH = os.path.join(os.path.expanduser("~"), ".wordify.json")
COLS = 5
LEVELS = {
    "chill": {"rows": 7, "forced_hard": False, "label": "chill"},
    "classic": {"rows": 6, "forced_hard": False, "label": "classic"},
    "brutal": {"rows": 5, "forced_hard": True, "label": "brutal"},
}
STARTING_HINTS = 3
HINTS_PER_WIN = 1
ORDINALS = ["1st", "2nd", "3rd", "4th", "5th", "6th", "7th"]
# THE WORDDSS
RAW_PACKS = {
    "outer space": """
    comet orbit solar lunar quark flare prove rover giant dwarf crest tidal light radio pulse space """,
    "the kitchen": """
    bacon flour mango olive spice sugar dough grill roast whisk syrup bread thyme basical cocoa honey melon pasta salad toast curry onion lemon peach cream sauce """,
    "outdoors": """
creek stone birch marsh cliff frost bloom tulip river cloud delta ridge brook aspen cedar maple grass field storm shore trail beach dunes fjord """,
    "creatures": """
koala zebra raven moose otter snail gecko finch tiger hyena camel sloth viper robin crane mouse shark whale bison lemur eagle goose skunk trout """,
    "feelings": """
brave jolly weary proud eager tense sweet happy moody giddy angry cross bored merry alert antsy dizzy lucky needy sassy witty quiet upset """,
    "music": """
chord tempo piano flute drumbs lyric banjo viola tenor disco remix brass opera blues waltz choir organ scale sharp verse """,
    "sports": """
skate cleat court medal coach arena rugby derby vault relay track pitch score match rally serve swing bench """,
    "tech": """
pixel cache debug cloud robot laser modem cyber array logic bytes video email patch stack queue proxy token virus mouse """,
    "colours": """
amber coral ivory olive beige khaki mauve azure lilac peach slate cream ebony sepia taupe blush """,
    "weather": """
storm sunny cloud sleet misty front gusty balmy chill frost blaze humid drift flood muggy """,
}
# words that are legal to type but never chosen as the answerr
RAW_EXTRA = """
crane slate adieu audio raise arise stare trace roast trail about where which their would could other after first these thing world where being every great might shall still those under while young water house night sound point piece paper party plant power price train trust truth uncle union unity upper urban usage valid value voice waste watch wheat wheel white whole whose woman worse worth wound write wrong crate plumb waltz ninja trove glide swoop brisk chalk dwell ember flock grasp hinge jolly knack kiosk latch nudge onset petal quill relic sonic usher vigor wince yield zonal amber charm draft evoke gruel hasty ideal jumbo mimic nomad ounce prism quota shard tulip vocal widow blaze cramp donut fable gloom hover inlay joust noble optic pouch quiet rusty spine thorn salet soare least stole irate cameo dolly eight fudge gravy happy input jelly knife llama moist noise ocean pride queen ruler sight tiger ultra vapor wagon xerox yacht zesty acorn badge candy dance elbow fancy glove honey igloo joker karma label money nurse olive pilot quirk river straw tulip udder
abaff abave abbot abidi abkar abort abuzz abyss acate acher acoin acton adawn admin adnex adore adrip adrue adult adusk aegis aface affix afire agamy aging agnel agoge agral agrin agust ahong aimer aitch akala akeki akpek alala alamo alary albus aldim aleph algum alias alibi alima allot allow aloma alone alowe amaze amble ambry ameed amido amiss amman amnic amort amper amula ancon anigh anima ankee annoy annul anoli ansar aport aptly araca arake ardeb ardor ardri areek arend argel argue arise arite aroma ascan ascot ascus ashes ashur aspic assis astir aswim athar atilt atone atour audio aurae aurar aurin autem avail avens await awake awash aweto awink awner awoke axion axled axoid ayous azyme baffy bahan bahut baioc baith baize bakal bakli balza banal bando bange banjo banns barff bargh baroi baron basta baste basto bathe batik batta beady beaky beamy beast bebay bedin bedub bedur befit begat begay begem begob behen beice beige bejel belah belar belle below bemix benne bepen berth betag betel betis betso betty bewig bhava bilby binna biose bipod birdy birle birma birse birsy bison bisti bitty bixin black blain blame bland blare blase bleak blibe blizz bloke bloom bloop blowy blues bluet bobac boden bodge bohea boily boist bolar boled bolly bolus boned bonus booze boozy borne bortz boser bossy botch bourn bowly bozal braca braid brain braky brass braxy breba breme brick brink briss brizz broil broma broon brown brugh bruke brute bucky bugre build bulky bully bumpy bunch burel burin burry busby bushy bussu butch butte byous caama cabal caban cabas cader cadgy cadus caeca caged caggy cairn cajun calid calor cameo canto capot capsa carer carls carte carve catty cebid cebur ceorl chair chais chaja chalk chang chaps chapt chark charr chary chaya chelp cheve chief chino chips chirk chord chort chous chria churr cicer cider cirri civvy clamb clank clart class clava clean cleft cleve clima clime cling clomb cloth clour clump clype coarb coati coaxy cobra codex colin compo conic conus cooee copis copse coral coset cosse cotty could courb covet covey coyan coyol coypu crank crave crawm creek crepe creta crick crier crile crime crock crook crool croon crowl croze cruck crude crunk crush crust ctene cubby cuffy culmy cupel cuppy curio curst curua cutin cutup cycle cymba cypre daddy dairi daker dakir daler damme danda dandy darky dasnt datil daver dayal deair deash death deben decad decay decus defog deism dekle delft delta delve demal demob denim depot detax dewan dewax dhoon dhyal diact dicer dicta didie diene dight dimer dimit dimly diota dital diter divan dizen dobla doddy doily domba donna dopey doria dorje dorty dowry dowse dozer draff drago drail drake drawl dread dream drift drink drome droop drown drusy dryth dubba ducat duhat dummy dumpy dunal dungy duppy durra durst duryl dutra dwelt dwine eager eagre early earth eaten eater echea eider eight eigne eland elect elude elves embog emcee emend emmet emote empty enapt enrut enter enure epopt erbia ergot erizo erode eruct erupt esker ethel etude evade evase every ewder exert exode extra eyoty eyrie eyrir fadge faffy fagot faker fakir fanal fanon farcy fated favor feast fecal feint felly felon felty femic feral ferme ferny feued fezzy fichu fiend fifth filch filly finer firer fiver fizzy flack flane flavo flawy flaxy fleam flews flick flier flipe flock flora flory flosh fluey fluky flume fluor fluty flype foamy foehn fogle fogon fohat foist folio folky fomes foray force fordy forel forte forty foyer franc frase fraud freet frike frill frist froom frost frown frump fudgy fungi furyl fused fusee gagee gaize gamut ganch ganga gappy gareh garle garoo gashy gault gaumy gazee genie genom genro genua genys geoid giant gilia gilly gilse girba glade glair glaky glaze glazy gleet glide glime gloea gloom glory glump gnawn goban gobbe golee goody goose gorce goyim grane grank grasp grate graze grece greed green grege grego grime gripe grist groan groin gross grosz grove grume guess guffy guijo guily guyer gynic hadji hairy haler halma halse halve hammy hamza hanch hanse haole hardy harka hasty haugh hauld haulm hazer hazle heeze heiau heloe hemen hemol hempy henad hence henna heugh hiant hilch hilum hinau hirer hiver hocco hoddy hogan hoist holer holey holla horme horny hotly houri hoven howdy howso huaco humet humpy hunky husho husky hutch hylic hyoid hyper ibota ictus idant iddat ideal idiot igloo ikona ileac ileus iliac illth imbat imber impot inapt incus indyl inept inerm infer infix ingle inlaw innet inorb insea intil intue iodic irade irene irone issue istle itcze itemy ivory izard jacal jacko jaded jalap jasey jawed jazzy jetty jewel jingo jiqui jocko jodel joola joshi judex judge jufti juger julid julio jumpy jupon jutka juvia kabel kados kakar kalon kappa kapur karma katha kayak keach kebab kench kerat kerel ketal ketch ketol ketyl keyed kiang kiley kinah kirve kishy kiswa kitab kithe kitty kiver kiyas knead kniaz knoll knout known koala koila kokan kokum korec korin kosin kraft kraut kreng kudos kugel lacca laced lache lacto lagen lagna laity laker lamba lamby laney lanum larva lasso latah laten latus laugh lauia laund lavic lawny layne lazar learn leave leban leech leges legua lenad lench lento leuch level levir liard libel lieve liker limma linch liner linja lisle litho litus loach loath lobar lochy loess login loper loral lough loxia lucre lungi lusky luxus lying lytta madly mafic mafoo magic maidy maleo mambo manes mangi mango manly manus marco marka marok masha mashy massa masse masty matzo maybe mazed mazer medic meese melam melic merch meril merit merle meros meshy messe messy metad metal meuse midgy midst milha mimly minar mince miqra misdo mixed mneme moggy moity molal molka molpe momme monel monny moory moosa moppy mopsy morga morne moroc moron morse morth moste motel moter motey mothy moudy mourn mowha mucic mucor mucro mucus mufty muley mummy munga mungo murza myrrh nabla naggy naght nairy nandu nanes natch nates naval navew nazim nazir neddy neeld neeze neoza netop netty nevus newsy nexal niata niece ninth nisus niton nobby nohow noily nokta nolle nomic nonce nonyl noose nosed nosey notch nucha nudge numen nurse nutty nylon oases obeah ocean ocher ocrea octad octan octic ocuby odoom ofter ogler oiler okrug onset oolly orang orate orcin organ orgia orgue orlop ormer oside osone ossal otkon otter oukia ounce outer ovine owler oxlip ozone paauw pacay padle paint paler palmo palsy palus panne pansy panto panty paper papyr parao paren parer pargo parry pashm passo paste patio pattu pause pawer pawky peaky pearl peaty pecan pedum peeoy pelon pence pengo penis penta perle peste petal phage phial phoca photo piaba picky pilau pilch pilum pilus pined pious pirol pishu plack plaga plage plane plant platy pleat plebs pleon plies plook plouk pluck pohna poind polio pombe poney pooka poppy pored porry porus posey posse potch potto power praam prank prawn preen prest prexy prich prill prima primp proal probe proem proof pross proxy pryse psoas psora psych pubic pubis puler pulse punga puppy purdy purga purge pussy pygmy pylar pyxis quaff quake quarl quata quawk queet quegh querl quiff quill quirk quoth raash radix radon rafty rainy rakan ramal ramet ramie randy raper raser raspy rasse ratch raupo razee ready reamy rearm rebia rebop rebut rebuy recta recto redia redig redye reefy reese reges reget regma relay relet remop repay repeg reree rerun resee resty retag retax retry revie rhema rheum rhino ricey rigor ripen river roach robin rocta rodeo roger rohan roleo romal rompy roove rosal rotal rotch rotor rovet rowen royet rufus rummy rumor rural ruvid sadhu sahib sahme saimy salar salix salol sambo samel sammy sanai sapin sappy sarsa sasan sassy saucy sauld sauty savvy sawah sayid scala scale scalt scamp scape scare scary scaum scaup scaur scene scent scind scoff scoke scoon scoot scorn scouk scowl scrap scrim scruf scudi scurf scuse seave sedum seech segue seize sella selly semen semic senam senso serab seraw sereh serge serin serio servo sesti setup sever sewed shady shako shaku shank shapy sharp shaup shawl shewa shice shift shirl shirt shoat shock shorn short shott shove shown shrug shure shyer sibyl sidth sieve sigla siper sirky siroc sisal sisel sitch sitio situs sixty sizar skeel skelf skene skere skewl skift skill skime skink skirp skoal slake slant slape sleet slept slete slick slime slimy slink slive slosh slows sloyd sluer sluig smalt smart smash smeek smich smily smook smoot smurr smyth snake snipe snirt snock snoke snout snowl snurl soary sobby soddy solay sonar soord sorra sorty souly south sowan sowar sowel spaid spald spale spane spank spasm spear speck speer spice spile spilt spiny spire spiro spode spoil spong spook spool sport sprew sprig spumy spunk squid staff stage staio stair stand stark staun stein stela stend steri stern stich stife stile stink stirp stith stoat stoma stond stood stoot story stour strae straw stray strip strue stuck stump stung sturt style suant sucre suddy suede suing suist suite suity sulka sumac sunny surah swami swang swape swarf swash swerd swing swipe swirl swore swosh swung syrup tabby tabic tabut tacit tacso taffy tairn taken taker talma talon taluk talus tamis tanha tapet tapis tapul taraf tarea tarfa tarok tarri tarry tarve taupo tawie tayra teart teary teaze telyn tembe tenor tenty tepal tepee terap terna terse theow there thewy thill thiol third thoft thole thong thore thram throe thumb thung thurl ticer tilde tilth tilty timed times timor tinge tirve tmema today toity tolly tonus toosh topee toper topic torii torve tossy touch touse towel tower toyon tozee tozer trace tramp trash trial trier trill trine trubu trunk tsere tsubo tubba tufan tumid tuner tungo turio tweil twine twink twiny twirk twite twixt tyken typer udell umiri unamo unapt unark unarm unbog unbow unbud uncus under undug unfew unfit ungod unhap unice unity unjam unked unken unlaw unled unnew unrid unrig unrip unsin untap until unwax upcut updry upfly upleg uppop upsup urali ureid urial urite urnae urubu usque usual utees utrum uvate uvito uvver vache vacoa vakia valet valor value vaned varve vault vealy veiny velal velar velic venue verek verge verse veuve vexed vidry vifda virga virtu visie visne vivax vodka vogue vomer wabby wader waird wakan waled wanly wanny wanty warty washy wasnt watch wauve waved webby weber weeps weepy weird weism welly westy wetly wevet whame whart whase whauk wheam wheki whewl which whift whilk whist whity whort wicky wifie willy wingy wiser withy wodgy womby wonky wooer woosh world worry wrang wrath wreak wryly wyver xebec xenia xenon xenyl xoana xylan yabbi yacal yahoo yaird yalla yarke yauld yeven yezzy yokel yourn yours yoven yummy zabra zapas zebub zesty zloty zogan zoist zonar zooid zooks zoons zowie zygon """
# --- 1. WORD PROCESSING ---


def clean_words(text):
    """Cleans raw text: converts to lowercase, filters for 5-letter alphabetical words, and removes duplicates."""
    return sorted({w.lower() for w in text.split() if len(w) == COLS and w.isalpha()})


WORDLIST_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "words5.txt")


def load_bundled_wordlist():
    """Loads the bundled 5-letter word list shipped alongside main.py, if present."""
    if os.path.exists(WORDLIST_PATH):
        with open(WORDLIST_PATH, encoding="utf-8", errors="ignore") as f:
            return clean_words(f.read())
    return []


PACKS = {name: clean_words(body) for name, body in RAW_PACKS.items()}
VALID_GUESSES = set(clean_words(RAW_EXTRA))
VALID_GUESSES.update(load_bundled_wordlist())
for _words in PACKS.values():
    VALID_GUESSES.update(_words)
# color pallete and the game states
# Background and tile colors (dark theme)
BG, TILE, EDGE, EDGE_HOT = "#0d0f16", "#1b2030", "#2c3446", "#5b6480"
# Text and UI element colors
KEY, INK, FADED, ACCENT = "#252c3d", "#f2f5fb", "#7f8798", "#7aa2ff"
# The three feedback types for a guess
HIT, NEAR, MISS = "hit", "near", "miss"
# Maps feedback to Green, Yellow, and Gray
COLOUR = {HIT: "#3fb96a", NEAR: "#d3a52c", MISS: "#39415a"}


def compare(guess, secret):
    """Scores a guess letter-by-letter (HIT = green, NEAR = yellow, MISS = gray).
    Handles hard letters that are duplicated so letters do not light up twice falsely."""
    result = [MISS] * COLS
    secret_chars = list(secret)
    guess_chars = list(guess)
    # the first pass finds exact matches
    for i in range(COLS):
        if guess_chars[i] == secret_chars[i]:
            result[i] = HIT
            secret_chars[i] = None
            guess_chars[i] = None
    # the second pass finds misplaced letters
    for i in range(COLS):
        if guess_chars[i] is not None and guess_chars[i] in secret_chars:
            result[i] = NEAR
            secret_chars[secret_chars.index(guess_chars[i])] = None
    return result
# ThE ui graphic (gui) appp


class WordifyApp:
    def __init__(self, root):
        self.root = root
        self.root.title(APP_NAME)
        self.root.configure(bg=BG)
        self.root.geometry("450x650")
        self.root.resizable(False, False)

        # GAME tracking variables
        self.current_level = "classic"
        self.max_rows = LEVELS[self.current_level]["rows"]  # 6 tries only
        self.secret_word = random.choice(list(VALID_GUESSES))
        self.current_row = 0
        self.current_col = 0
        self.board_text = [
            ["" for _ in range(COLS)] for _ in range(self.max_rows)]
        self.create_widgets()

    def create_widgets(self):
        # Title Label at the top of the window
        title_label = tk.Label(self.root, text=APP_NAME.upper(), fg=INK, bg=BG, font=("Arial", 20, "bold"))
        title_label.pack(pady=10)
        
        # Frame that holds the letter boxes (grid)
        self.grid_frame = tk.Frame(self.root, bg=BG)
        self.grid_frame.pack(pady=10)
        
        # Create the grid of tiles visually
        self.tiles = []
        for r in range(self.max_rows):
            row_tiles = []
            for c in range(COLS):
                tile = tk.Label(
                    self.grid_frame, text="", width=4, height=2,
                    bg=TILE, fg=INK, font=("Arial", 14, "bold"),
                    relief="solid", bd=1
                )
                tile.grid(row=r, column=c, padx=4, pady=4)
                row_tiles.append(tile)
            self.tiles.append(row_tiles)

        self.status_label = tk.Label(self.root, text="Type your guess using your keyboard!", fg=ACCENT, bg=BG, font=("Arial", 11))
        self.status_label.pack(pady=15)
        self.root.bind("<Key>", self.handle_key)

    def handle_key(self, event):
        """Runs whenever the player presses a key on their keyboard."""
        char = event.char.lower()
        if event.keysym == "Return":
            self.submit_guess()
            return
        if event.keysym == "BackSpace":
            if self.current_col > 0:
                self.current_col -= 1
                self.board_text[self.current_row][self.current_col] = ""
                self.update_grid()
            return
        if len(char) == 1 and char.isalpha():
            if self.current_col < COLS:
                self.board_text[self.current_row][self.current_col] = char.upper()
                self.current_col += 1
                self.update_grid()

    def update_grid(self):
        """Redraws the letters onto the visual Tkinter tiles on the screen."""
        for r in range(self.max_rows):
            for c in range(COLS):
                letter = self.board_text[r][c]
                self.tiles[r][c].config(text=letter)

    def submit_guess(self):
        """Validates and scores the user's guess when they hit Enter."""
        if self.current_col < COLS:
            self.status_label.config(text="Not ENOUGH letters")
            return

        guess = "".join(self.board_text[self.current_row]).lower()
        if guess not in VALID_GUESSES:
            self.status_label.config(text="Not in the WORD list!")
            return

        feedback = compare(guess, self.secret_word)
        for c in range(COLS):
            status = feedback[c]
            color = COLOUR[status]
            self.tiles[self.current_row][c].config(bg=color, fg=INK)

        if guess == self.secret_word:
            self.status_label.config(text="YOU WINNN GREATT JOBB")
            self.root.unbind("<Key>")
            return

        self.current_row += 1
        self.current_col = 0
        if self.current_row >= self.max_rows:
            self.status_label.config(text=f"Game Over! The word was: {self.secret_word.upper()}")
            self.root.unbind("<Key>")


if __name__ == "__main__":
    root = tk.Tk()
    app = WordifyApp(root)
    root.mainloop()
