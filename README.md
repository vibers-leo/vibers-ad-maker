# Vibers Ad Maker

**한 번의 요청으로 PC와 모바일에 맞춘 광고 두 장을 만들어요.**

![AI레시피 모임 초대 PC 배너](examples/pc.png)

Create desktop and mobile ads from local assets with Codex or Python. No rendering API key required.

## 제작 사례 · AI레시피 모임

<img src="examples/mobile.png" width="480" alt="AI가 궁금해요? 질문 하나면 돼요. 매주 토요일 11시 수영 카페 마실">

처음 오는 사람의 질문에 답하는 문장을 제목으로 골랐어요. 모임을 표현한 AI 일러스트를 오른쪽에 두고, 모바일에서는 버튼을 덜어내 일정과 장소를 한 줄로 유지했어요.

## 설치 · Install

Git, Python 3.9 이상, Chrome 또는 Chromium을 준비하세요. 한글 출력에는 한글 폰트가 필요해요.
광고를 만들 프로젝트의 루트에서 실행하고 Codex를 다시 시작하세요.

```sh
git clone https://github.com/vibers-leo/vibers-ad-maker.git .agents/skills/vibers-ad-maker
```

> $vibers-ad-maker 우리 프로젝트의 공개 이미지와 소개 문구로 PC·모바일 광고를 만들어줘. 작은 화면에서도 제목이 읽히는지 확인해줘.

## 첫 광고 · Quick start

이미지 없이 가상의 메모 앱으로 테스트할 수 있어요.

```sh
python3 .agents/skills/vibers-ad-maker/scripts/banner.py --name 'Focus Note' --title '오늘 할 일,|한 줄로 시작해요' --cta '첫 메모 쓰기' --color '#25345A' --out campaign-01
```

<img src="examples/basic.png" width="320" alt="Focus Note 텍스트 광고 예시">

| 파일 | 용도 |
|---|---|
| campaign-01/pc.png | PC 1600×191 |
| campaign-01/mobile.png | 모바일 640×232 |
| campaign-01/copy.json | 문구와 연결 주소, 에셋 경로 |

다시 만들 때는 새 출력 폴더를 지정하세요. 광고 링크는 게재할 때 별도로 연결해요.

## 내 이미지로 만들기

상단 사례처럼 만들려면 본인의 가로 사진이나 일러스트를 public/cafe.png에 준비하세요. 제목의 세로선은 모바일 줄바꿈 위치예요.

```sh
python3 .agents/skills/vibers-ad-maker/scripts/banner.py \
  --editorial --name 'AI레시피' --photo public/cafe.png \
  --title 'AI가 궁금해요?|질문 하나면 돼요' \
  --detail '매주 토요일 11시 · 수영 카페 마실' \
  --cta '모임 둘러보기' --color '#BE431E' --out campaign-02
```

투명 제품 이미지와 밝은 로고 조합이라면 [스튜디오 모드](SKILL.md)를 참고하세요.
렌더러는 파일만 저장해요. 별도 AI 이미지 생성에는 비용이 발생할 수 있어요.

## Usage rights

No open-source license has been selected. Example images and brand marks are shown for demonstration. Use assets you have permission to publish.
