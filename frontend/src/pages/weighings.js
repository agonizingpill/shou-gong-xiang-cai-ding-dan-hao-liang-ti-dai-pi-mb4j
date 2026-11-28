        import {workspace} from '../workspace.js';
        import {el} from '../dom.js';

        const page = {
  "title": "实称记录",
  "module": "称重与交货",
  "caption": "实称记录",
  "detail": "核销后可登记实称干重。交货前已有实称的订单按实称判断是否达到约定最低干重。交货后晚到的称重若短重，单独记欠交克数，同一笔称重重试不重复累计。",
  "path": "/weighings",
  "columns": [
    {
      "name": "code",
      "label": "称重编号"
    },
    {
      "name": "order_ref",
      "label": "订单"
    },
    {
      "name": "dry_g",
      "label": "实称干重 g"
    },
    {
      "name": "late",
      "label": "交货后晚到"
    },
    {
      "name": "short_g",
      "label": "记欠交 g"
    },
    {
      "name": "weighed_at",
      "label": "入账时间"
    }
  ],
  "layout": "flip",
  "view": "table",
  "actions": [
    {
      "name": "record_weighing",
      "label": "登记实称干重",
      "path": "/weighings/record",
      "fields": [
        {
          "name": "code",
          "label": "称重编号",
          "kind": "text",
          "initial": "W-024"
        },
        {
          "name": "order_ref",
          "label": "订单号",
          "kind": "text",
          "initial": "SO-024"
        },
        {
          "name": "dry_g",
          "label": "实称干重 g",
          "kind": "float",
          "initial": 305
        }
      ],
      "help": "同一称重编号重试返回原记录；交货后晚到的短重另记欠交克数。",
      "roles": [
        "operator",
        "reviewer"
      ],
      "success": "已写入"
    }
  ]
};

        export const {title} = page;
        export const key = "weighings";
        export async function render(root, role) {
          await workspace(root, role, page);
        }
