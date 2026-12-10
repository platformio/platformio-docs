import type {ReactNode} from 'react';
import Content from '@theme-original/DocItem/Content';
import type ContentType from '@theme/DocItem/Content';
import type {WrapperProps} from '@docusaurus/types';
import Spotlight from '@site/src/components/Spotlight';

type Props = WrapperProps<typeof ContentType>;

// Spotlight above the page content
export default function ContentWrapper(props: Props): ReactNode {
  return (
    <>
      <Spotlight zoneId={1} />
      <Content {...props} />
    </>
  );
}
