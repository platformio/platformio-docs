import type {ReactNode} from 'react';
import clsx from 'clsx';
import Link from '@docusaurus/Link';
import useBaseUrl from '@docusaurus/useBaseUrl';
import type {Props} from '@theme/Footer/Logo';

// The footer is dark in both color modes, so one white logo is enough;
// the stock ThemedImage renders a light/dark pair of the same image
export default function FooterLogo({logo}: Props): ReactNode {
  const image = (
    <img
      className={clsx('footer__logo', logo.className)}
      src={useBaseUrl(logo.src)}
      alt={logo.alt}
      width={logo.width}
      height={logo.height}
      style={logo.style}
    />
  );
  return logo.href ? (
    <Link href={logo.href} target={logo.target}>
      {image}
    </Link>
  ) : (
    image
  );
}
