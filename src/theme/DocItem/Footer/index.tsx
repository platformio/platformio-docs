import type {ReactNode} from 'react';
import Footer from '@theme-original/DocItem/Footer';
import type FooterType from '@theme/DocItem/Footer';
import type {WrapperProps} from '@docusaurus/types';
import Spotlight from '@site/src/components/Spotlight';

type Props = WrapperProps<typeof FooterType>;

// Spotlight below the page footer
export default function FooterWrapper(props: Props): ReactNode {
  return (
    <>
      <Footer {...props} />
      <Spotlight zoneId={8} />
    </>
  );
}
