# Danh sách dự án. Số là số thứ tự hình trong items.json. Sửa chữ ở đây rồi chạy lại build.py.
def r(a,b): return list(range(a,b+1))
GROUPS=[("km",("Khuyến mãi & TMĐT","Promotion & e-commerce")),("so",("Social","Social")),
        ("in",("In ấn & POSM","Print & POS")),("mo",("Video & cá nhân","Motion & personal"))]
# ảnh dựng mô phỏng: ghi nhãn "mockup"
MOCK=set(r(626,633)+r(656,658)+r(662,665)+[670,671,663,707,711,712]+r(725,727)+r(646,651)
         +r(493,494)+r(500,501)+r(248,258)+r(240,244)+[219,270,284,641,653,325,320])
F=[
 dict(slug="trung-thu",title=("Trọn vị mùa trăng","Full taste of the moon"),client="Tứ Trà Signature",
  tags=("Chiến dịch mùa vụ · Poster · POS","Seasonal campaign · Poster · POS"),cover=635,
  items=[634,635,636,536,538,540,627,630,631,633,628,629,626,632],
  task=("Ra mắt bộ thức uống Trung Thu, nổi bật giữa mùa lễ hội và đồng bộ từ poster đến điểm bán.",
        "Launch a Mid-Autumn drink line that stands out in the festive season and stays consistent from poster to store."),
  idea=("Đặt ly nước dưới trăng tròn, đèn lồng và cành hoa trên nền cam vàng ấm. Mỗi vị một poster, chung một bố cục.",
        "Each drink sits under a full moon with lanterns and blossoms on a warm amber backdrop. One layout, one poster per flavour."),
  role=("Thiết kế key visual, bộ poster và phối cảnh ứng dụng tại quán.","Key visual, poster series and in-store mockups.")),
 dict(slug="set-qua-tet",title=("Set quà Tết","Tet gift set"),client="Milano Coffee",
  tags=("Bao bì · In ấn · Quà tặng","Packaging · Print · Gifting"),cover=649,
  items=[649,646,648,647,650,651,641,653,654,639,323,642,643,321,324,322,221,222,220,637,640],
  task=("Làm bộ quà Tết mang nhận diện thương hiệu, đủ sang để biếu tặng.","A branded Tet gift set that feels worth giving."),
  idea=("Đỏ và vàng làm chủ đạo, chữ TẾT đặt trong hình thoi, lặp lại trên bao lì xì, liễng, thẻ treo và giỏ quà.",
        "Red and gold, the word TET in a diamond, repeated across envelopes, couplets, tags and the basket."),
  role=("Thiết kế bộ ấn phẩm, làm việc với nhà in, dựng phối cảnh.","Designed the print set, worked with the printer, built the mockups.")),
 dict(slug="cold-brew",title=("Bộ sưu tập Cold Brew","Cold Brew collection"),client="Milano Coffee",
  tags=("Ra mắt sản phẩm · Menu · POS","Product launch · Menu · POS"),cover=667,
  items=[667,666,659,660,661,656,657,670,664,665,658,662,663,671,668],
  task=("Giới thiệu dòng cold brew ba vị sao cho khách nhìn là phân biệt được từng vị.","Introduce a three-flavour cold brew line that reads at a glance."),
  idea=("Nền trời sáng, ly đặt trên bục đá cùng nguyên liệu thật. Một phong cách cho poster, standee, menu và sticker bàn.",
        "A bright sky, glasses on stone plinths with real ingredients. One look across posters, standees, menu and table stickers."),
  role=("Thiết kế poster, social, menu và phối cảnh trưng bày.","Posters, social assets, menu and display mockups.")),
 dict(slug="euro-2024",title=("Euro 2024: Hứng hực","Euro 2024 fever"),client="Nhà Đức Milano",year="2024",
  tags=("Chiến dịch sự kiện · Đại lý","Event campaign · Dealer"),cover=678,
  items=[678,673,677,674,682,675,676,679,680,681,683,684,685,672,687,686],
  task=("Tận dụng mùa Euro để kéo đại lý mua combo và khách tham gia dự đoán.","Use the Euro season to push dealer combos and a prediction game."),
  idea=("Không khí sân cỏ: xanh đậm, chữ khối nghiêng, linh vật cầm bóng. Một bộ nhận diện cho thể lệ, combo và minigame.",
        "Stadium energy: deep blue, slanted block type and a mascot with a ball, across rules, combos and the mini game."),
  role=("Thiết kế key visual và toàn bộ ấn phẩm chương trình.","Key visual and the full campaign asset set.")),
 dict(slug="vong-quay-may-man",title=("Vòng quay may mắn","Lucky wheel"),client="Milano Coffee",
  tags=("Minigame · Key visual · Motion","Mini game · Key visual · Motion"),cover=689,
  items=[689,688,692,694,695,690,691,696,697,698,699],
  task=("Biến chương trình tặng quà khi mua hàng thành một trò chơi khách muốn thử.","Turn a purchase giveaway into a game people want to try."),
  idea=("Vòng quay làm nhân vật chính, hai phiên bản màu tím và vàng, có video kêu gọi chạm để quay.",
        "The wheel is the hero, in purple and amber versions, with a tap-to-spin video."),
  role=("Thiết kế key visual, các kích cỡ, thể lệ và video ngắn.","Key visual, resizes, rules layout and a short video.")),
 dict(slug="lipton",title=("Lipton","Lipton"),client="Lipton Việt Nam",year="2024",
  tags=("Video ngắn · Quảng cáo số","Short video · Digital ads"),cover=701,
  items=[701,704,702,700,703],
  task=("Quảng cáo trà chanh đào và bộ quà Tết của Lipton trên kênh số.","Digital ads for Lipton peach-lemon tea and Tet packs."),
  idea=("Vàng Lipton làm nền, sản phẩm chuyển động cùng trái cây và nước, thông điệp một câu.",
        "Lipton yellow, product moving with fruit and water, one-line message."),
  role=("Thiết kế và dựng chuyển động.","Design and motion.")),
]
def P(slug,g,vi,en,client,cover,items,dv,de,year=""):
    return dict(slug=slug,group=g,title=(vi,en),client=client,cover=cover,items=items,desc=(dv,de),year=year)
O=[
 P("flash-sale-thang-8","km","Flash sale tháng 8","August flash sale","Milano Coffee",74,[74,73,75,77,78,76,84,85],"Bộ banner săn quà cho đại lý: combo 30kg, 50kg và giờ vàng.","Dealer flash-sale banners: 30kg and 50kg combos."),
 P("flash-sale-thang-7","km","Flash sale tháng 7","July flash sale","Milano Coffee",160,r(159,163),"Banner combo cà phê hạt với quà tặng kèm.","Coffee bean combo banners with free gifts."),
 P("flash-sale-ca-phe-sua","km","Flash sale cà phê sữa","Milk coffee flash sale","Milano Coffee",165,r(164,167),"Combo khuyến mãi cà phê sữa cho đại lý.","Milk coffee combo offers for dealers."),
 P("milano-day","km","Milano Day 9/2024","Milano Day Sep 2024","Milano Coffee",90,r(89,93),"Bộ combo ngày hội tháng 9, tông xanh biển và cát.","September combo day in a summer beach palette.","2024"),
 P("ocany","km","Ra mắt nước Ocany","Ocany water launch","Ocany",117,[117,119,120,121,122],"Key visual ra mắt nước uống ion kiềm và ưu đãi mua tặng.","Launch visuals and offers for alkaline water."),
 P("combo-may-pha","km","Combo máy xay, máy pha","Grinder and espresso combo","Milano Coffee",153,[152,153,154,155,156,158],"Trình bày giá và quà tặng cho combo máy móc.","Pricing and gift layouts for equipment bundles."),
 P("dai-ly-khai-truong","km","Đại lý khai trương","Dealer grand opening","Milano Coffee",181,[181,183,182,177,178,179,192,194,195,190,191],"Bộ ấn phẩm khai trương cửa hàng đại lý trong tháng 7 và 8.","Grand opening kit for dealer stores."),
 P("nguoi-ay-la-ai","km","Người ấy là ai?","Who is the one?","Milano Coffee",124,r(123,128),"Chuỗi hình vinh danh theo kiểu gameshow với linh vật.","Game-show style awards series with the mascot."),
 P("thong-bao-don-hang","km","Thông báo xử lý đơn","Order processing notices","Milano Coffee",168,r(168,170),"Thông tin lịch giao nhận dịp lễ, rõ ràng và có không khí.","Holiday delivery schedules made clear."),
 P("thuong-mai-dien-tu","km","Thương mại điện tử","E-commerce","Milano Coffee · Shopee · Lazada",33,[33,31,34,35,36,37,38,45,46,47,48,49,51,52,53,54,56,57,58,59,60,61,62,63,64,65,66,67,68,69,30,32],"Hình khuyến mãi theo ngày sale trên sàn.","Marketplace campaign artwork for each sale day."),
 P("milano-social","so","Milano Coffee social","Milano Coffee social","Milano Coffee",349,[349,342,343,344,345,348,353,350,351,335,336,337,432,434,435,436,437,438,439,440,441,443,444,445,446,447,448,449,450,452],"Bài đăng hằng ngày: sản phẩm, minigame, câu chuyện thương hiệu.","Everyday posts: product, games and brand stories."),
 P("chup-san-pham","so","Chụp ảnh sản phẩm","Product photography","Milano Coffee",410,[410,398,402,403,412,413,417,418,408,395,405,407,391,390,396,409,420,422,366,373,378,379],"Chụp, chỉnh và lên bố cục cho ảnh thức uống.","Shooting, retouching and layout for drinks."),
 P("nhuong-quyen","so","Nhượng quyền & quảng cáo Google","Franchise ads","Milano Coffee",359,[359,357,360,361,356,364,340,341,338,428,334,426,339],"Quảng cáo nhượng quyền nhiều kích cỡ và bài đăng.","Franchise display ads in multiple sizes."),
 P("tra-oi-hong","so","Trà ổi hồng","Pink guava tea","Milano Coffee",546,[546,547,548,545,973],"Hình chủ đạo và video cho thức uống mới.","Key visuals and video for a new drink."),
 P("thanh-moc-nhiet-doi","so","Thanh mộc nhiệt đới","Tropical tea","Milano Coffee",543,[542,543,544,406,392],"Hình mùa hè tươi trên nền xanh biển.","Bright summer visuals."),
 P("tu-tra","so","Tứ Trà Signature","Tu Tra Signature","Tứ Trà Signature",541,[541,532,533,534,535,537,539],"Social và combo khuyến mãi cho thương hiệu trà.","Social posts and combos for a tea brand."),
 P("benh-vien-tmh","so","Bệnh viện Tai Mũi Họng SG · SIBC","ENT Hospital & SIBC Clinic","BV Tai Mũi Họng Sài Gòn · SIBC",10,[10,6,1,2,4,5,7,11,12,13,14,15,17,19,22,23,24,25,26,28,8,16,18,9,21],"Nội dung y khoa dễ hiểu và quảng cáo thẩm mỹ.","Clear health content and aesthetic clinic ads."),
 P("ma-hai","so","Bánh mì Má Hải","Ma Hai banh mi","Bánh mì Má Hải",506,[506,512,520,523,524,519,518,510,515,509,513,521,522,507,495,496,497,498,499,493,501],"Social, tờ rơi, standee và voucher.","Social, flyers, standees and vouchers.","2019"),
 P("bibigo","so","Bibigo: Chuyến xe Hàn","Bibigo food truck","Bibigo",558,[558,583,579,563,607,585,593,587,590],"Video và banner nhiều kích cỡ cho chuỗi hoạt động đường phố.","Videos and display banners for a street activation.","2023"),
 P("bosch","so","Bosch gia dụng","Bosch appliances","Bosch",621,[620,621,622,623,624,610,612,554,555,556,553],"Hình sản phẩm và combo ưu đãi.","Product visuals and bundle offers."),
 P("clover","so","Dự án agency","Agency work","Clover Ads",550,[550,551,552,976,975,559,611,619,614,615],"Nhiều khách hàng: Uriage, dịch vụ B2B, khai trương quán.","Mixed clients: Uriage, B2B services, openings.","2023"),
 P("menu","in","Thiết kế menu","Menu design","Milano Coffee · Má Hải",727,[727,725,726,230,231,531],"Menu đèn, menu bàn và menu gấp.","Lightbox, table and folded menus."),
 P("background-led","in","Background LED","LED backdrops","Milano Coffee",712,[712,711,707,293,292,294,289,295],"Phông màn hình cho tiệc cuối năm, Giáng sinh, kỷ niệm.","Screen backdrops for company events."),
 P("bao-bi","in","Bao bì","Packaging","Milano Coffee",207,r(205,211),"Túi cà phê và hộp sản phẩm.","Coffee bags and product boxes."),
 P("posm","in","POSM tại quán","In-store POS","Milano Coffee",250,[250,252,232,234,236,237,238,239,229,223,224,225,226,227,212,219,284,270,267,268,269,274,246,272,276,279],"Standee, poster, bảng hiệu và voucher.","Standees, posters, signage and vouchers."),
 P("dong-phuc-bang-chi-dan","in","Đồng phục & bảng chỉ dẫn","Uniforms and wayfinding","Milano Coffee",317,[317,316,318,285,286,287,333],"Tạp dề nhân viên và bảng hướng dẫn văn phòng.","Staff aprons and office signage."),
 P("video-quang-cao","mo","Video & teaser","Video and teasers","Milano Coffee · khác",959,[959,957,958,969,972,961,971,954,950,982,956,955,968,970,979,981],"Teaser, video TikTok và Facebook.","Teasers, TikTok and Facebook videos."),
 P("du-an-ca-nhan","mo","Dự án cá nhân","Personal motion","Tự làm",881,r(875,889),"Hoạt hình 2D và chữ chuyển động làm để luyện tay.","2D animation and kinetic type practice."),
]
REEL=[(701,0),(959,2),(973,3),(558,2),(958,3),(692,2),(954,6),(956,8),(704,2),(972,4),(583,3),(971,4)]

# ---- Nội dung lấy từ portfolio cũ (sites.google.com/view/lamduy-portfolio/work) ----
GD=("Graphic designer","Graphic designer"); AD=("Art direction, graphic designer","Art direction, graphic designer")
MG=("Motion graphic designer","Motion graphic designer"); AM=("Art direction, motion graphic designer","Art direction, motion graphic designer")
TXT={
 "trung-thu":dict(year="2025",role=AD,
  about=("Chiến dịch ra mắt sản phẩm thức uống mới vào dịp Trung Thu, sản phẩm được thể hiện dưới ánh trăng, nơi bảng màu lễ hội, hình minh họa sản phẩm và các chi tiết truyền thống kết nối thành trải nghiệm nhất quán. Hệ thống hình ảnh được tối ưu để vừa thu hút từ mặt tiền cửa hàng, vừa duy trì nhận diện xuyên suốt tại bàn và trong quy trình phục vụ.",
         "A Mid-Autumn launch for new drinks, shown under the moonlight, where a festive palette, product illustration and traditional details form one consistent experience. The visuals draw people in from the storefront and stay recognisable at the table and through service."),
  goal=("Xây dựng bộ nhận diện Trung thu nổi bật, tạo không khí mùa lễ hội và tăng mức độ ghi nhớ thương hiệu tại mọi điểm chạm bán lẻ.",
        "Build a standout Mid-Autumn identity that sets the festive mood and lifts brand recall at every retail touchpoint."),
  scope=("Social post, poster kính A1, poster bàn A5, tem máy rung, tem dán ly 10 × 3 cm.","Social posts, A1 window poster, A5 table poster, buzzer sticker, 10 × 3 cm cup seal.")),
 "set-qua-tet":dict(year="2024",role=AD,
  idea=("Ý tưởng khai thác những biểu tượng Tết quen thuộc bằng ngôn ngữ tạo hình hiện đại, kết hợp sắc đỏ may mắn, họa tiết truyền thống và chất liệu quà biếu trang trọng. Hệ thống thiết kế tạo cảm giác ấm áp, gần gũi nhưng vẫn đủ nổi bật tại điểm bán và trong khoảnh khắc trao tặng.",
        "Familiar Tet symbols in a modern visual language: lucky red, traditional motifs and gift-worthy materials. Warm and familiar, yet visible at the point of sale and at the moment of giving."),
  goal=("Xây dựng bộ quà Tết mang cảm giác ấm áp, thân thuộc và đậm bản sắc Việt.","A Tet gift set that feels warm, familiar and distinctly Vietnamese."),
  scope=("Ly giấy, thẻ treo hai mặt, bao lì xì, liễng treo trang trí giỏ quà.","Paper cups, two-sided tags, lucky envelopes and hanging couplets for the basket.")),
 "cold-brew":dict(year="2024",role=AD,
  about=("Milano Coffee giới thiệu bộ sưu tập Cold Brew ba hương vị qua một thế giới thị giác nơi sương núi hòa quyện cùng nét tươi mát nhiệt đới.",
         "Milano Coffee introduces a three-flavour Cold Brew collection through a world where mountain mist meets tropical freshness."),
  goal=("Xây dựng hệ thống ra mắt nhất quán, tạo khác biệt cho từng thức uống nhưng vẫn bảo đảm khả năng nhận diện tức thì tại cửa hàng và trên mạng xã hội.",
        "A consistent launch system that sets each drink apart while staying instantly recognisable in store and on social."),
  scope=("Standee, poster A1, poster bàn A5, decal bàn 15 cm, bảng menu, bài đăng mạng xã hội.","Standee, A1 poster, A5 table poster, 15 cm table decal, menu board, social posts.")),
 "euro-2024":dict(year="2024",
  about=("Chương trình thúc đẩy doanh số đại lý trong mùa Euro 2024 của Milano Coffee, kết hợp đồ họa lấy cảm hứng từ sân vận động, gói ưu đãi, cơ chế dự đoán kết quả, nội dung số linh hoạt và hệ thống banner mặt tiền.",
         "A Milano Coffee dealer sales push for Euro 2024: stadium-inspired graphics, offer bundles, a score prediction game, flexible digital content and storefront banners."),
  idea=("Thiết kế lấy sân vận động làm visual chính cho mùa Euro. Ánh đèn, cờ, pháo giấy và hình ảnh cổ động viên tạo không khí sự kiện, trong khi sản phẩm, lịch thi đấu và thông tin ưu đãi được sắp xếp tập trung trên hệ bục trung tâm để bảo đảm bố cục rõ ràng và làm nổi bật thông tin bán hàng.",
        "The stadium is the key visual. Lights, flags, confetti and fans set the mood, while products, fixtures and offers sit on a central podium so the layout stays clear and the sales message leads."),
  scope=("Bài đăng mạng xã hội, banner mặt tiền 5 m × 0,8 m tại điểm bán.","Social posts and 5 m × 0.8 m storefront banners.")),
 "vong-quay-may-man":dict(
  about=("Chương trình tương tác gồm hai đợt của Milano Coffee, phát triển cơ chế vòng quay trúng thưởng thành một hệ thống hình ảnh linh hoạt trên landing page, ấn phẩm số, truyền thông đại lý, vật phẩm in ấn và video truyền thông.",
         "A two-wave Milano Coffee promotion that turns a prize wheel into a flexible visual system across the landing page, digital assets, dealer communication, print and video."),
  scope=("Landing page, video Facebook Reels và TikTok, bài đăng trên website và ứng dụng nội bộ.","Landing page, Facebook Reels and TikTok videos, posts on the website and internal app.")),
 "lipton":dict(year="2023",role=AM,client="Lipton Vietnam"),
 "ocany":dict(about=("Hệ thống hình ảnh chủ đạo với sắc xanh xuyên suốt, kết nối câu chuyện sản phẩm, nội dung cung cấp kiến thức và chương trình khuyến mãi trên từng thiết kế.",
                     "A key visual system in blue that ties the product story, educational content and promotions together.")),
 "flash-sale-thang-8":dict(
  about=("Chương trình ưu đãi dành cho khách hàng mua số lượng lớn diễn ra trong hai ngày của Milano Coffee, được triển khai với hình ảnh chủ đạo giàu năng lượng, hai mức ưu đãi 30 kg và 50 kg.",
         "A two-day Milano Coffee offer for bulk buyers, with a high-energy key visual and two tiers: 30 kg and 50 kg."),
  idea=("Visual sử dụng bảng màu tương phản cao và hệ typography ưu tiên con số để người xem nhận diện mức ưu đãi ngay trong vài giây. Các combo được gom thành từng cụm rõ ràng nhằm giúp chương trình mua số lượng lớn vẫn dễ đọc trên social và banner đại lý.",
        "High-contrast colour and number-first typography show the offer in seconds. Combos are grouped so bulk deals stay readable on social and dealer banners.")),
 "thuong-mai-dien-tu":dict(about=("Bộ nhận diện hình ảnh dành cho các nền tảng thương mại điện tử, gồm ảnh đại diện sản phẩm, banner gian hàng, hình ảnh combo khuyến mãi và nội dung mạng xã hội truyền thông ưu đãi.",
                                  "Visuals for e-commerce platforms: product thumbnails, shop banners, combo offer images and promotional social content.")),
 "milano-social":dict(year="2022 - 2024",role=GD),
 "tu-tra":dict(year="2025",role=GD),
 "benh-vien-tmh":dict(year="2025 - 2026",role=GD),
 "clover":dict(year="2022 - 2024",role=GD),
 "ma-hai":dict(year="2020",role=GD),
 "menu":dict(year="2024 - 2025",role=GD,client="Milano Coffee · Tứ Trà Signature"),
 "background-led":dict(year="2023 - 2025",role=GD,client="Milano Coffee · Agency"),
 "video-quang-cao":dict(year="2022 - 2024",role=MG),
 "bibigo":dict(year="2023",role=MG),
}
for _p in F+O:
    if _p in F:
        for _k in ('task','idea','role','year'): _p.pop(_k,None)
    _p.update(TXT.get(_p['slug'],{}))

# ---- Video YouTube trên portfolio cũ: (mã video, dọc hay ngang, tên) ----
_bv=[p for p in O if p['slug']=='benh-vien-tmh'][0]
_bv['yt']=[("jZBJh5ey0lw",True,"Booking"),("5hVA-_h6zlY",True,"Reel nội soi"),("NLXVKIvvYbs",True,"Combo nội soi"),("r0rrnLYuEdg",True,"Thanh toán VNPay")]
_fv=P("brainhance-audora","mo","BrainHance AI & Audora AI","BrainHance AI & Audora AI","Brain Hance AI · Audora AI","yt:qPQ8RL5yvGc",[],
      "Video hoạt hình giới thiệu cho hai sản phẩm AI.","Animated explainer videos for two AI products.","2025")
_fv['role']=("Art direction, motion graphic designer","Art direction, motion graphic designer")
_fv['yt']=[("qPQ8RL5yvGc",False,"BrainHance"),("0ZDKG9P8gws",False,"Audora.ai")]
O.insert([p['slug'] for p in O].index('du-an-ca-nhan'),_fv)
