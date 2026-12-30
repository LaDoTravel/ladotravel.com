"""Bản tiếng Anh + tiếng Hàn của /blog/da-lat-thang-1/ (dịch từ bài tiếng Việt cập nhật 13/12/2026, không thêm số liệu mới)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_lang import make

SLUG = 'da-lat-thang-1'
DATE = '2026-12-30'
ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'site')
NOTE = {'en': ' (Vietnamese)', 'ko': ' (베트남어)'}
SRC = ['https://vinwonders.com/ko/wonderpedia/news/%eb%8b%a4%eb%9e%8f-1%ec%9b%94-%eb%82%a0%ec%94%a8-da-lat/',
       'https://mytour.vn/vi/blog/bai-viet/trai-nghiem-an-tuong-tai-da-lat-thang-1-voi-nhung-diem-tham-quan-doc-dao.html',
       'https://mia.vn/cam-nang-du-lich/trai-nghiem-du-lich-da-lat-thang-mot-ngap-tran-sac-hoa-nhung-ngay-giap-tet-1673',
       'https://vtcnews.vn/con-bao-nhieu-ngay-nua-den-tet-nguyen-dan-2027-ar1054508.html']


def has(lang, slug):
    return os.path.exists(os.path.join(ROOT, lang, 'blog', slug, 'index.html'))


def L(lang, slug, text):
    """Link tới bản cùng ngôn ngữ nếu có, chưa có thì tới bài tiếng Việt kèm ghi chú."""
    if has(lang, slug):
        return '<a href="../%s/index.html">%s</a>' % (slug, text)
    return '<a href="../../../blog/%s/index.html" hreflang="vi">%s</a>%s' % (slug, text, NOTE[lang])


def T(head, rows):
    h = ''.join('<th>%s</th>' % x for x in head)
    r = ''.join('<tr>' + ''.join('<td>%s</td>' % c for c in row) + '</tr>' for row in rows)
    return '<div class="tblwrap"><table><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>' % (h, r)


def more(lang, items):
    return [(s, t) for s, t in items if has(lang, s)]


# ================= ENGLISH =================
E = lambda s, t: L('en', s, t)
en_body = f'''<h2 id="m1">Da Lat weather in January</h2>
{T(['Measure', 'January'], [
 ['Typical temperature', 'About 13–22°C'],
 ['Early morning, hill areas', 'Can drop to 12°C or lower'],
 ['Rain', 'Little – the middle of the dry season'],
 ['Sky', 'Gentle sunshine, clear skies']])}
<p>These are typical values over many years; check the forecast about 3 days before you go.</p>
<h2 id="m2">What to wear in Da Lat in January?</h2>
<ul><li>Daytime: a T-shirt or shirt plus a light jacket.</li>
<li>Evening and early morning: a sweater or thick jacket and a scarf.</li>
<li>Cloud hunting or tea hills at dawn: a wool hat and gloves.</li>
<li>Sunscreen and lip balm: the highland sun is strong and the wind is dry.</li></ul>
<h2 id="m3">What is beautiful in Da Lat in January?</h2>
<ul><li><strong>Cherry blossoms (mai anh dao)</strong> start to bloom, usually at their best from mid-January to Tet. See {E("mai-anh-dao-da-lat", "the 2027 cherry blossom calendar and viewing spots")}.</li>
<li><strong>Van Thanh and Thai Phien flower villages</strong> are in their Tet flower season.</li>
<li><strong>Cloud hunting</strong> in the morning at Cau Dat and Da Phu hill – dry-season skies often bring beautiful sunrises. See {E("san-may-da-lat", "cloud hunting tips")}.</li>
<li><strong>Da Lat Flower Festival 2026</strong> keeps some flower spaces open until 3 January 2027. See {E("festival-hoa-da-lat-2026", "the Flower Festival schedule")}.</li></ul>
<h2 id="m4">Is Da Lat crowded in January?</h2>
<ul><li><strong>1 January 2027 (New Year's Day)</strong> falls on a Friday, making a long weekend: very crowded, book rooms early.</li>
<li><strong>Mid-January</strong>: usually more relaxed, good for cherry blossoms.</li>
<li><strong>Late January – early February 2027</strong>: the run-up to Tet (the 23rd day of the 12th lunar month is 30 January 2027), visitor numbers rise; Lunar New Year (Tet) is 6 February 2027.</li></ul>
<p>For fewer crowds: go midweek, roughly 5–25 January.</p>
<h2 id="m5">Suggested 3-day itinerary in January</h2>
<ol><li><strong>Day 1:</strong> stroll around Xuan Huong Lake and Tran Hung Dao street; night market in the evening.</li>
<li><strong>Day 2:</strong> cloud hunting at Cau Dat at dawn, cherry blossoms on the tea hills; Van Thanh flower village in the afternoon.</li>
<li><strong>Day 3:</strong> Valley of Love or Langbiang; buy local specialities and head home.</li></ol>
<p>See also {E("lich-trinh-da-lat", "Da Lat 3-day itinerary")}. For regions, food and seasons, see the <a href="../../index.html">Lam Dong travel guide</a>.</p>'''

en_faq = [
    ('How cold is Da Lat in January?', 'Usually about 13–22°C; early mornings in the hills can be 12°C or lower.'),
    ('Does it rain in Da Lat in January?', 'Rarely, because January is the middle of the dry season.'),
    ('What flowers bloom in Da Lat in January?', 'Cherry blossoms (mai anh dao) start to bloom, along with Tet flowers in the Van Thanh and Thai Phien flower villages.'),
    ('Should I visit Da Lat in January?', 'Yes. It is dry, cool and full of flowers. Avoid 1 January and the days just before Tet if you don\'t like crowds.'),
]
en_toc = [('m1', 'Weather in January'), ('m2', 'What to wear'), ('m3', 'What is beautiful'),
          ('m4', 'Is it crowded?'), ('m5', '3-day itinerary')]
en_more = more('en', [('don-nam-moi-2027-da-lat', 'New Year 2027 in Da Lat'), ('mai-anh-dao-da-lat', 'Da Lat cherry blossoms 2027'),
                      ('mong-dao-nguyen-da-lat', 'Mong Dao Nguyen cherry blossom forest'), ('da-lat-thang-nao-dep-nhat', 'Best time to visit Da Lat'),
                      ('san-may-da-lat', 'Cloud hunting in Da Lat'), ('da-lat-tet-2027', 'Tet 2027 in Da Lat')])
en_src = list(zip(SRC, [
    'VinWonders – Da Lat weather in January (Korean)',
    'Mytour – Da Lat in January (Vietnamese)',
    'MIA.vn – Flower villages before Tet (Vietnamese)',
    'VTC News – Key dates of Tet 2027 (Vietnamese)']))

make('en', SLUG, DATE,
     'Da Lat weather in January 2027: 13–22°C, how cold, what to wear | LaDo',
     'Da Lat in January 2027: weather, what to wear, what to see',
     'Da Lat weather in January 2027: about 13–22°C, little rain, cold mornings and nights. What to wear, cherry blossoms, crowds at New Year and before Tet (6 Feb 2027).',
     'January is the middle of the dry season in <strong>Da Lat</strong>: sunny, little rain, temperatures usually about 13–22°C, with cold early mornings and nights. '
     'This is when cherry blossoms start to bloom and the flower villages enter their Tet season. In 2027 Lunar New Year (Tet) falls on 6 February, so late January already has a pre-Tet atmosphere.',
     en_toc, en_body, en_faq, en_more, en_src,
     ('Da Lat', 'Da Lat weather in January 2027: about 13–22°C, dry season, cherry blossoms, what to wear and when crowds peak.'))

# ================= KOREAN =================
K = lambda s, t: L('ko', s, t)
ko_body = f'''<h2 id="m1">1월 달랏 날씨</h2>
{T(['항목', '1월'], [
 ['평균 기온', '약 13–22°C'],
 ['이른 아침, 언덕 지역', '12°C 이하로 내려갈 수 있음'],
 ['비', '적음 – 건기 한가운데'],
 ['하늘', '햇살이 부드럽고 맑음']])}
<p>여러 해 동안의 일반적인 수치이므로, 출발 약 3일 전에 일기예보를 확인하세요.</p>
<h2 id="m2">1월 달랏 여행 옷차림</h2>
<ul><li>낮: 티셔츠나 셔츠에 얇은 겉옷.</li>
<li>저녁과 이른 아침: 스웨터나 두꺼운 외투, 목도리.</li>
<li>새벽 운해 보기나 차밭 언덕: 털모자와 장갑.</li>
<li>자외선 차단제와 립밤: 고원의 햇볕이 강하고 바람이 건조합니다.</li></ul>
<h2 id="m3">1월 달랏에서 볼 만한 것</h2>
<ul><li><strong>벚꽃(마이안다오, mai anh đào)</strong>이 피기 시작하며, 보통 1월 중순부터 뗏(설)까지가 가장 아름답습니다. {K("mai-anh-dao-da-lat", "2027 벚꽃 개화 시기와 명소")}를 참고하세요.</li>
<li><strong>반탄(Vạn Thành)·타이피엔(Thái Phiên) 꽃마을</strong>은 뗏 꽃 수확철입니다.</li>
<li><strong>운해 보기</strong>: 아침에 꺼우닷(Cầu Đất), 다푸(Đa Phú) 언덕 – 건기에는 일출이 아름다운 날이 많습니다. {K("san-may-da-lat", "운해 보기 팁")}을 참고하세요.</li>
<li><strong>달랏 꽃 축제 2026</strong>의 일부 꽃 공간은 2027년 1월 3일까지 열립니다. {K("festival-hoa-da-lat-2026", "꽃 축제 일정")}을 참고하세요.</li></ul>
<h2 id="m4">1월 달랏은 붐비나요?</h2>
<ul><li><strong>2027년 1월 1일(신정)</strong>은 금요일이라 긴 주말이 됩니다: 매우 붐비니 숙소를 일찍 예약하세요.</li>
<li><strong>1월 중순</strong>: 보통 덜 붐비며 벚꽃 구경에 좋습니다.</li>
<li><strong>1월 말 – 2027년 2월 초</strong>: 뗏 직전(음력 12월 23일이 2027년 1월 30일)으로 관광객이 점점 늘어나며, 음력 설(뗏)은 2027년 2월 6일입니다.</li></ul>
<p>덜 붐비게 가려면 주중, 대략 1월 5일–25일 사이에 가세요.</p>
<h2 id="m5">1월 3일 일정 추천</h2>
<ol><li><strong>1일차:</strong> 쑤언흐엉 호수(Hồ Xuân Hương), 쩐흥다오(Trần Hưng Đạo) 거리 산책; 저녁에는 야시장.</li>
<li><strong>2일차:</strong> 새벽 꺼우닷 운해 보기, 차밭 언덕의 벚꽃; 오후에는 반탄 꽃마을.</li>
<li><strong>3일차:</strong> 사랑의 계곡(Thung lũng Tình yêu) 또는 랑비앙(Langbiang); 특산품을 사고 귀가.</li></ol>
<p>{K("lich-trinh-da-lat", "달랏 3일 일정")}도 함께 보세요. 지역, 음식, 계절 정보는 <a href="../../index.html">람동 여행 가이드</a>에 있습니다.</p>'''

ko_faq = [
    ('1월 달랏은 몇 도인가요?', '보통 약 13–22°C이며, 언덕 지역의 이른 아침은 12°C 이하일 수 있습니다.'),
    ('1월 달랏에 비가 오나요?', '1월은 건기 한가운데라 비가 거의 오지 않습니다.'),
    ('1월 달랏에는 어떤 꽃이 피나요?', '벚꽃(마이안다오)이 피기 시작하고, 반탄·타이피엔 꽃마을에서 뗏 꽃을 볼 수 있습니다.'),
    ('1월에 달랏에 가도 좋을까요?', '네. 건조하고 시원하며 꽃이 많습니다. 붐비는 것이 싫다면 1월 1일과 뗏 직전은 피하세요.'),
]
ko_toc = [('m1', '1월 날씨'), ('m2', '옷차림'), ('m3', '볼 만한 것'), ('m4', '붐비나요?'), ('m5', '3일 일정')]
ko_more = more('ko', [('don-nam-moi-2027-da-lat', '2027 새해 달랏'), ('mai-anh-dao-da-lat', '달랏 벚꽃 2027'),
                      ('mong-dao-nguyen-da-lat', '몽다오응우옌 벚꽃 숲'), ('da-lat-thang-nao-dep-nhat', '달랏 여행 최적기'),
                      ('san-may-da-lat', '달랏 운해 보기'), ('da-lat-tet-2027', '2027 뗏 달랏')])
ko_src = list(zip(SRC, [
    'VinWonders – 1월 달랏 날씨 (한국어)',
    'Mytour – 1월 달랏 (베트남어)',
    'MIA.vn – 뗏 직전 꽃마을 (베트남어)',
    'VTC News – 2027 뗏 주요 날짜 (베트남어)']))

make('ko', SLUG, DATE,
     '1월 달랏 날씨 2027: 13–22°C, 얼마나 추울까, 옷차림 | LaDo',
     '2027년 1월 달랏: 날씨, 옷차림, 볼거리',
     '2027년 1월 달랏 날씨: 약 13–22°C, 비가 적고 아침저녁은 춥습니다. 옷차림, 벚꽃, 신정과 뗏(2027년 2월 6일) 직전 혼잡 시기.',
     '1월은 <strong>달랏</strong>의 건기 한가운데입니다. 맑고 비가 적으며 기온은 보통 약 13–22°C이고, 이른 아침과 밤은 춥습니다. '
     '벚꽃이 피기 시작하고 꽃마을은 뗏 꽃 수확철에 들어갑니다. 2027년 음력 설(뗏)은 2월 6일이라 1월 말에는 이미 설 분위기가 납니다.',
     ko_toc, ko_body, ko_faq, ko_more, ko_src,
     ('달랏', '2027년 1월 달랏 날씨: 약 13–22°C, 건기, 벚꽃, 옷차림과 붐비는 시기.'))
