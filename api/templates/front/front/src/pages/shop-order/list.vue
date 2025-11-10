<template>
	<div :style='{"width":"100%","padding":"20px 7%","margin":"10px auto","position":"relative","background":"none"}'>

















		<div class="back_box">
			<el-button class="backBtn" size="mini" @click="backClick">
				<span class="icon iconfont icon-jiantou33"></span>
				<span class="text">return</span>
			</el-button>
		</div>
		<div class="section-title" :style='{"padding":"10px","borderColor":"#ddd","margin":"0 0 20px","color":"#333","textAlign":"center","display":"block","background":"rgba(255,255,255,.1)","borderWidth":"1px 0","width":"100%","lineHeight":"1.5","fontSize":"28px","borderStyle":"solid","fontWeight":"550"}'>my order</div>
		<el-tabs v-model="activeName" @tab-click="handleClick">
			<el-tab-pane label="Not Paid" name="Not Paid"></el-tab-pane>
			<el-tab-pane label="paid" name="paid"></el-tab-pane>
			<el-tab-pane  label="shipped" name="shipped"></el-tab-pane>
			<el-tab-pane label="completed" name="completed"></el-tab-pane>
			<el-tab-pane label="refunded" name="refunded"></el-tab-pane>
			<el-tab-pane label="canceled" name="canceled"></el-tab-pane>
		</el-tabs>
		<el-table :data="tableData" style="width: 100%" >
			<el-table-column label="order reference" prop="orderid"></el-table-column>
			<el-table-column label="name" align="center" width="200px">
				<template slot-scope="scope">
					<div class="shangpin">
						<el-image style="width: 100px; height: 100px;flex: 1" :src="baseUrl + scope.row.picture" fit="fill"></el-image>
						<span style="margin-left: 10px;flex: 1" >{{ scope.row.goodname }}</span>
					</div>
				</template>
			</el-table-column>
			<el-table-column label="Price">
				<template slot-scope="scope">
					<span v-if="(scope.row.type == 1 || scope.row.type == 3)&&scope.row.price>0"><span :style='{"fontSize":"12px"}'>￥</span>{{ scope.row.price }}</span>
					<span v-if="scope.row.type == 2&&scope.row.price>0">{{ scope.row.price }}积分</span>
				</template>
			</el-table-column>
			<el-table-column label="quantity" prop="buynumber"></el-table-column>
			<el-table-column label="total prices">
				<template slot-scope="scope">
					<span v-if="(scope.row.type == 1 || scope.row.type == 3)&&scope.row.total>0"><span :style='{"fontSize":"12px"}'>￥</span>{{ scope.row.total }}</span>
					<span v-if="scope.row.type == 2&&scope.row.total>0">{{ scope.row.total }}积分</span>
				</template>
			</el-table-column>
			<el-table-column label="address" prop="address"></el-table-column>
			<el-table-column label="phone number" prop="tel"></el-table-column>
			<el-table-column label="consignee" prop="consignee"></el-table-column>
			<el-table-column label="order time" prop="addtime"></el-table-column>
			<el-table-column label="remark" prop="remark"></el-table-column>
			<el-table-column label="Return review" prop="sfsh" v-if="changeReturnGoods()">
				<template slot-scope="scope">
					<el-tag type="success" v-if="scope.row.sfsh=='Yes'">已通过</el-tag>
					<el-tag type="warning" v-if="scope.row.sfsh=='待审核'">待审核</el-tag>
					<el-tag type="danger" v-if="scope.row.sfsh=='No'">未通过</el-tag>
				</template>
			</el-table-column>
			<el-table-column label="Review reply" prop="shhf"></el-table-column>
			<el-table-column label="Operation" width="150">
				<template slot-scope="scope">
					<el-button v-show="activeName == 'Not Paid'" type="success" :style='{"margin":"2px auto",}' size="mini" @click="beforePay(scope.row)">支付</el-button>
					<el-button v-show="activeName == 'Not Paid'" type="danger" :style='{"margin":"2px auto",}' size="mini" @click="cancel(scope.row)">cancel</el-button>
					<el-button v-show="activeName == 'paid'" type="danger" :style='{"margin":"2px auto",}' size="mini" @click="refund(scope.row)">{{scope.row.total>0?'退款':'退订'}}</el-button>
					<el-button v-if="scope.row.logistics" type="warning" :style='{"margin":"2px auto",}' size="mini" @click="logistics(scope.row)">logistics</el-button>
					<el-button v-if="activeName == 'completed'&&scope.row.sfsh==''&&changeReturnGoods()" type="danger" :style='{"margin":"2px auto",}' size="mini" @click="returnGood(scope.row)">退货</el-button>
					<el-button v-show="activeName == 'completed'" type="primary" :style='{"margin":"2px auto",}' size="mini" @click="toDetail(scope.row)">评价</el-button>
					<el-button v-show="activeName == 'shipped'" type="success" :style='{"margin":"2px auto",}' size="mini" @click="confirm(scope.row)">confirm receipt</el-button>
					<el-button v-show="activeName == 'paid'&&btnAuth('orders/' + activeName,'二维码')" type="success" :style='{"margin":"2px auto",}' size="mini" @click="qrcodeClick(scope.row)">二维码</el-button>
				</template>
			</el-table-column>
		</el-table>
		<el-pagination
			background
			id="pagination" class="pagination"
			:pager-count="7"
			:page-size="pageSize"
			:page-sizes="pageSizes"
			prev-text="<"
			next-text=">"
			:hide-on-single-page="true"
			:layout='["total","prev","pager","next","sizes","jumper"].join()'
			:total="total"
			:style='{"padding":"0","margin":"20px auto","whiteSpace":"nowrap","color":"#333","textAlign":"center","width":"100%","fontSize":"16px","fontWeight":"500","order":"50"}'
			@current-change="curChange"
			@size-change="sizeChange"
			@prev-click="prevClick"
			@next-click="nextClick"
			></el-pagination>

		<el-dialog title="logistics信息" :visible.sync="logisticsVisible" width="30%">
			<div class="ql-snow ql-editor" v-html="logisticsText"></div>
		</el-dialog>
		<el-dialog title="退货理由" :visible.sync="returngoodVisible" width="30%">
			<el-input v-model="returnGoodForm.returnreason" type="textarea" placeholder="退货理由"></el-input>
			<el-tag v-for="(item,index) in reasonList" :key="index" :type="item.type" style="cursor: pointer;margin: 5px 5px 0 0;" @click="reasonClick(item.title)">{{item.title}}</el-tag>
			<div style="margin: 20px 0 0">
				<el-button type="primary" style="margin-left: 10px;" @click="returnGoodSave">确认</el-button>
				<el-button type="danger" style="margin-left: 10px;" @click="returngoodVisible=false">cancel</el-button>
			</div>
		</el-dialog>
		<el-dialog title="二维码" :visible.sync="codeVisible" width="490px">
			<div id="qrcode"></div>
		</el-dialog>
		<el-dialog title="验证支付Password" :visible.sync="payPasswordVisible" width="20%">
			<el-input type="password" v-model="payPassword" placeholder="支付Password" style="width: 100%;"></el-input>
			<span slot="footer" class="dialog-footer">
				<el-button @click="payPasswordVisible=false">return</el-button>
				<el-button @click="payConfirm" type="success">确认支付</el-button>
			</span>
		</el-dialog>
	</div>
</template>

<script>
	import config from '@/config/config';
	import QRCode from 'qrcode2';
	export default {
		data() {
			return {
				layouts: '',
				baseUrl: config.baseUrl,
				activeName: 'Not Paid',
				tableData: [],
				total: 1,
				pageSize: 10,
				pageSizes: [],
				totalPage: 1,
				session: {},
				userTableName: localStorage.getItem('UserTableName'),
				codeVisible: false,
				logisticsVisible: false,
				logisticsText: '',
				returngoodVisible: false,
				returnGoodForm: {
					returnreason: ''
				},
				reasonList: [{
					title: '买多了',
					type: ''
				}, {
					title: '不想要了',
					type: 'info'
				}, {
					title: '与原图不符',
					type: 'warning'
				}, {
					title: 'The quality of the goods is poor',
					type: 'danger'
				}, ],
				payPasswordVisible: false,
				payPassword: '',
				payForm: {},
			}
		},
		created() {
			this.getSession();
			this.getMyOrderList(1);
		},
		computed: {
			userid(){
				return localStorage.getItem('frontUserid')
			},
			username(){
				return localStorage.getItem('username')
			},
		},
		methods: {
			qrcodeClick(row) {
				this.codeVisible = true
				this.$nextTick(()=>{
					if(document.getElementById('qrcode').innerHTML!=null) {
						document.getElementById('qrcode').innerHTML = ''
					}
					var qrcode = new QRCode(document.getElementById('qrcode'), {
						text: row.orderid,
						width: 450,
						height: 450,
						colorDark : "#000000",
						colorLight : "#ffffff",
						correctLevel : QRCode.CorrectLevel.H
					});
				})
			},
			btnAuth(tableName,key){
				return this.isBackAuth(tableName,key)
			},
			backClick() {
				this.$router.push('/index/center')
			},
			getSession() {
				this.$http.get(this.userTableName+'/session', {emulateJSON: true}).then(res => {
					if (res.data.code == 0) {
						this.session = res.data.data;
					}
				});
			},
			handleClick(tab, event) {
				tab.activeName = event.target.outerText;
				this.getMyOrderList(1);
			},
			toDetail(row) {
				this.$router.push({path: '/index/'+row.tablename+'Detail', query: {id: row.goodid}});
			},
			handleAction(index, row) {
				if (index == 'paid' && this.session.money < row.total) {
					this.$message.error('余额不足，请先充值');
					return;
				}
	
				row.status = index;
				this.$http.post('orders/update', row).then(res => {
					if (res.data.code == 0) {
						if (index == 'paid') this.session.money -= row.total;
						if (index == 'refunded' && row.type == 1) this.session.money += row.total;
						if (index == 'refunded' && row.type == 2) this.session.jifen += row.total;
						if (index == 'paid' || index == 'refunded') {
							this.session.money = this.session.money.toFixed(2);
							this.$http.post(this.userTableName+'/update', this.session).then(res => {});
						}
						this.$message({
							message: 'The operation was successful',
							type: 'success',
							duration: 1500,
							onClose: () => {
								this.getMyOrderList(1);
							}
						});
					}
				});
			},
			// 退款
			refund(item) {
				this.$confirm(`${item.total>0?'confirm退款吗？退款amount将return账户中。':'YesNo退订？'}`, "hint", {
					confirmButtonText: "confirm",
					cancelButtonText: "cancel",
					type: "warning"
				}).then(() => {
					// 获取product details信息
					this.$http.get(item.tablename+'/info/'+item.goodid, {}).then(res => {
						// commodity information
						let good = res.data.data;
						// User当前User信息
						let table = localStorage.getItem("UserTableName");
						this.$http.get(table+'/session', {}).then(res => {
							this.user = res.data.data;
							if(item.type==1||item.type==3) {
								// If there are points for this product
								if (good.jf) {
									this.user.jf = (Number(this.user.jf) - Number(item.total)).toFixed(2);
								}
								this.user.money = (Number(this.user.money) + Number(item.total)).toFixed(2);
								// Update the User's balance
								this.$http.post(table+'/update', this.user).then(res => {
									item.status = 'refunded'
									localStorage.setItem('sessionForm',JSON.stringify(this.user))
									this.$http.post(`orders/update`, item).then(res => {
										if(item.tablename == `remaishangpin`){
											// Add back to inventory quantity
											good.alllimittimes = good.alllimittimes + item.buynumber;
											this.$http.post(`remaishangpin/update`, good).then(res => {
											});
										}
										this.$message({
											message: `${item.total>0?'退款成功':'退订成功'}`,
											type: 'success',
											duration: 1500,
											onClose: () => {
												this.getMyOrderList(1);
											}
										});
									});
								});
							} else if(item.type==2) {
								this.user.jf = Number(this.user.jf) + Number(item.total);
								// Update the User's balance
								this.$http.post(table+'/update', this.user).then(res => {
									item.status = 'refunded'
									localStorage.setItem('sessionForm',JSON.stringify(this.user))
									this.$http.post(`orders/update`, item).then(res => {
										if(item.tablename == `remaishangpin`){
											// Add back to inventory quantity
											good.alllimittimes = good.alllimittimes + item.buynumber;
											this.$http.post(`remaishangpin/update`, good).then(res => {
											});
										}
										this.$message({
											message: `${item.total>0?'退款成功':'退订成功'}`,
											type: 'success',
											duration: 1500,
											onClose: () => {
												this.getMyOrderList(1);
											}
										});
									});
								});
							}
						});
					});
				});
			},
			//logistics
			logistics(row) {
				this.logisticsText = row.logistics;
				this.logisticsVisible = true;
			},
			//退货
			returnGood(item){
				this.returnGoodForm = item
				this.returngoodVisible = true
			},
			reasonClick(name) {
				if (this.returnGoodForm.returnreason) {
					this.returnGoodForm.returnreason = this.returnGoodForm.returnreason + '，' + name
				} else {
					this.returnGoodForm.returnreason = name
				}
				this.$forceUpdate()
			},
			returnGoodSave() {
				this.$confirm(`confirm退货吗？审核通过后退款amount将return账户中。`, "hint", {
					confirmButtonText: "confirm",
					cancelButtonText: "cancel",
					type: "warning"
				}).then(() => {
					this.returnGoodForm.sfsh = '待审核'
					this.$http.post(`orders/update`, this.returnGoodForm).then(res => {
						this.$message({
							message: '申请成功',
							type: 'success',
							duration: 1500,
							onClose: () => {
								this.getMyOrderList(1);
								this.returngoodVisible = false
							}
						});
					})
				});
			},

			beforePay(item){
				if(localStorage.getItem('hasPayPassword')&&localStorage.getItem('hasPayPassword')==1) {
					this.payPassword = ''
					this.payPasswordVisible = true
					this.payForm = JSON.parse(JSON.stringify(item))
				}else {
					this.pay(item)
				}
			},
			payConfirm() {
				let that = this
				if(this.payPassword == this.session.paypassword) {
					this.$message({
						message: '支付Password正确！',
						type: 'success',
						duration: 1500,
						onClose(){
							that.payPasswordVisible = false
							that.pay(that.payForm)
						}
					});
				}else {
					this.$message({
						message: '支付Password错误！',
						type: 'error',
						duration: 1500
					});
				}
			},
			// 支付
			pay(item) {
				// 获取product details信息
				this.$http.get(item.tablename+'/info/'+item.goodid, {}).then(res => {
					// commodity information
					let data = res.data.data;
					// User当前User信息
					let table = localStorage.getItem("UserTableName");
					this.$http.get(table+'/session', {}).then(res => {
						this.user = res.data.data;
						// 判断余额YesNo充足
						if (Number(this.user.money) < Number(item.total)) {
							this.$message({
								message: '余额不足，请先充值',
								type: 'error',
								duration: 1500
							});
							return
						}
						// If there are points for this product
						if (data.jf) {
							this.user.jf = Number((Number(this.user.jf) + Number(item.total)).toFixed(2));
						}
						this.user.money = Number((Number(this.user.money) - Number(item.total)).toFixed(2));
						// Update the User's balance
						this.$http.post(table+'/update', this.user).then(res => {
							item.status = 'paid'
							localStorage.setItem('sessionForm',JSON.stringify(this.user))
							this.$http.post(`orders/update`, item).then(res => {
								this.$message({
									message: '支付成功',
									type: 'success',
									duration: 1500,
									onClose: () => {
										this.getMyOrderList(1);
									}
								});
							});
						});
					});
				});
			},
			confirm(item){
				this.$confirm(`YesNoconfirm收货？`, "hint", {
					confirmButtonText: "confirm",
					cancelButtonText: "cancel",
					type: "warning"
				}).then(() => {
					item.status = 'completed'
					this.$http.post(`orders/update`, item).then(async res => {
						await this.$http.post(`${item.tablename}/info/${item.goodid}`).then(async rs=>{
							if(rs.data.data.sales||rs.data.data.sales==0) {
								rs.data.data.sales = Number((Number(rs.data.data.sales) + Number(item.buynumber)).toFixed(0))
								await this.$http.post(`${item.tablename}/update`,rs.data.data).then(rs2=>{})
							}
						})
						this.$message({
							message: 'confirm receipt成功',
							type: 'success',
							duration: 1500,
							onClose: () => {
								this.getMyOrderList(1);
							}
						});
					});
				});
			},
			cancel(item){
				this.$confirm(`YesNocancel订单？`, "hint", {
					confirmButtonText: "confirm",
					cancelButtonText: "cancel",
					type: "warning"
				}).then(() => {
					item.status = 'canceled'
					this.$http.post(`orders/update`, item).then(res => {
						// 获取product details信息
						this.$http.get(item.tablename+'/info/'+item.goodid, {}).then(res => {
							// commodity information
							let good = res.data.data;
							if(item.tablename == `remaishangpin`){
								// Add back to inventory quantity
								good.alllimittimes = good.alllimittimes + item.buynumber;
								this.$http.post(`remaishangpin/update`, good).then(res => {
								});
							}
							this.$message({
								message: '订单cancel成功',
								type: 'success',
								duration: 1500,
								onClose: () => {
									this.getMyOrderList(1);
								}
							});
						});
					});
				});
			},
			getMyOrderList(page) {
				let params = {
					page, limit: this.pageSize,sort:'addtime',order:'desc', status: this.activeName
				}
				this.$http.get('orders/mch/list', {params: params}).then(res => {
					if (res.data.code == 0) {
						this.tableData = res.data.data.list;
						this.total = res.data.data.total;
						this.pageSize = Number(res.data.data.pageSize);
						this.totalPage = res.data.data.totalPage;
						if(this.pageSizes.length==0){
							this.pageSizes = [this.pageSize, this.pageSize*2, this.pageSize*3, this.pageSize*5];
						}
					}
				});
			},
			curChange(page) {
				this.getMyOrderList(page);
			},
			prevClick(page) {
				this.getMyOrderList(page);
			},
			sizeChange(size){
				this.pageSize = size
				this.getMyOrderList(1);
			},
			nextClick(page) {
				this.getMyOrderList(page);
			},
		}
	}
</script>

<style rel="stylesheet/scss" lang="scss" scoped>
	.section {
		width: 1000px;
		margin: 0 auto;
	}

	.shangpin {
		display: flex;
	}
	.el-tabs /deep/ .el-tabs__nav-wrap {
		background: #fff;
		padding: 10px;
	}
</style>
