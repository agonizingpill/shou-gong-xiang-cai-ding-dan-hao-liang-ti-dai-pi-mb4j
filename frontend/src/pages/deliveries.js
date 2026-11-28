        import {workspace} from '../workspace.js';
        import {el} from '../dom.js';

        const page = {
  "title": "足重免称交货",
  "module": "称重与交货",
  "caption": "交货放行",
  "detail": "交货前无实称时，按实领克数减预测损耗、再减同架留出损耗低估量的九成分位判断免称；达到约定最低干重才放行。交货页保留当时的放行依据快照。",
  "path": "/deliveries",
  "columns": [
    {
      "name": "code",
      "label": "交货单号"
    },
    {
      "name": "order_ref",
      "label": "订单"
    },
    {
      "name": "card",
      "label": "核销制单"
    },
    {
      "name": "basis",
      "label": "放行依据"
    },
    {
      "name": "released_g",
      "label": "放行干重 g"
    },
    {
      "name": "minimum_g",
      "label": "约定最低干重 g"
    },
    {
      "name": "short_g",
      "label": "晚到欠交累计 g"
    },
    {
      "name": "evidence",
      "label": "放行依据快照"
    }
  ],
  "layout": "flip",
  "view": "table",
  "actions": [
    {
      "name": "deliver",
      "label": "交货放行",
      "path": "/deliveries/deliver",
      "fields": [
        {
          "name": "code",
          "label": "交货单号",
          "kind": "text",
          "initial": "DL-024"
        },
        {
          "name": "card",
          "label": "已核销制单",
          "kind": "text",
          "initial": "BC-024"
        }
      ],
      "help": "已有实称按实称判定；否则按足重免称推算。未达约定最低干重会拒绝放行。",
      "roles": [
        "reviewer"
      ],
      "success": "已写入"
    }
  ]
};

        export const {title} = page;
        export const key = "deliveries";
        export async function render(root, role) {
          await workspace(root, role, page);
        }
