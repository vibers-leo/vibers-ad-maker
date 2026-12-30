# Vibers Ad Maker

프로젝트의 로고와 제품 이미지로 PC와 모바일 광고를 만드는 Codex 스킬입니다.
Create local PNG ads from your project assets with Python 3.9+ and Chrome or Chromium. No API key required for rendering.

## 설치 / Install
프로젝트 루트에서 실행한 뒤 Codex를 다시 시작하세요.
```sh
git clone https://github.com/vibers-leo/vibers-ad-maker.git .agents/skills/vibers-ad-maker
```
Codex에 `$vibers-ad-maker 이 프로젝트의 공개 에셋으로 광고 두 장을 만들어줘`라고 요청하세요.

## 직접 실행 / CLI
```sh
python3 .agents/skills/vibers-ad-maker/scripts/banner.py --name 'My App' --title 'One idea|every morning' --cta 'Explore' --out campaign-01
```
기존 폴더를 덮어쓰지 않으므로 다음 실행에는 새 출력 경로를 지정하세요.
투명 제품 이미지와 밝은 로고가 있다면 위 명령에 다음 옵션을 추가하세요.
```sh
--studio --photo public/product.png --logo public/logo.png --detail 'New this week' --color '#212039'
```
Outputs are pc.png (1600×191), mobile.png (640×232) and copy.json. Review text and asset rights before publishing. The script does not upload or place ads.
이미지 생성 도구를 별도로 사용하는 경우 해당 도구의 이용 조건과 비용이 적용됩니다.
