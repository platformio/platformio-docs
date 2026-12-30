import type {ReactNode} from 'react';
import DocBreadcrumbs from '@theme-original/DocBreadcrumbs';
import type DocBreadcrumbsType from '@theme/DocBreadcrumbs';
import type {WrapperProps} from '@docusaurus/types';
import Spotlight from '@site/src/components/Spotlight';

type Props = WrapperProps<typeof DocBreadcrumbsType>;

// Spotlight above the breadcrumbs
export default function DocBreadcrumbsWrapper(props: Props): ReactNode {
  return (
    <>
      <Spotlight zoneId={1} />
      <DocBreadcrumbs {...props} />
    </>
  );
}
