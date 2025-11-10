<template>
	<div class="center-preview">
		<div class="center-title">{{ title }}</div>
		<div class="center-info">
			<div class="center-info-title">Personal Information</div>

			<div class="img-box" v-if="userTableName=='yonghu'">
				<img :src="sessionForm.touxiang?baseUrl + sessionForm.touxiang:require('@/assets/avator.png')">
			</div>
			<div class="info-item1" v-if="userTableName=='yonghu'">
				<span class="icon iconfont icon-geren14"></span>
				<div class="label">UserAccount：</div>
				<div class="text">{{sessionForm.yonghuzhanghao}}</div>
			</div>
			<div class="info-item2" v-if="userTableName=='yonghu'">
				<span class="icon iconfont icon-fenxiang"></span>
				<div class="label">User Name：</div>
				<div class="text">{{sessionForm.yonghuxingming}}</div>
			</div>
			<div class="info-item3" v-if="userTableName=='yonghu'">
				<span class="icon iconfont icon-shijian16"></span>
				<div class="label">Gender：</div>
				<div class="text">{{sessionForm.xingbie}}</div>
			</div>
			<div class="info-item4" v-if="userTableName=='yonghu'">
				<span class="icon iconfont icon-qianshuxieyi"></span>
				<div class="label">Contact Information：</div>
				<div class="text">{{sessionForm.lianxifangshi}}</div>
			</div>
			<div class="info-item5" v-if="userTableName=='yonghu'">
				<span class="icon iconfont icon-touxiang05"></span>
				<div class="label">余额：</div>
				<div class="text">{{sessionForm.money}}</div>
			</div>
		
		</div>
	
		<div class="center-box">
			<div class="center-tab-view">
				<div class="center-tab" :class="activeName=='Personal Center'?'is-active':''" @click="handleClick('Personal Center')">Personal Center</div>
				<div class="center-tab" :class="activeName=='Change Password'?'is-active':''" @click="handleClick('Change Password')">Change Password</div>
				<div class="center-tab" v-if="hasBack(item.menu,item.child[0].tableName)" v-for="(item,index) in menuList" :key="index" @mouseenter="centerTabEnter(item.child[0].tableName)" @mouseleave="centerTabEnter('')" @click="menuClick(item.child[0],item.child.length)">
					<template v-if="item.child.length==1">
						{{item.child[0].menu}}
					</template>
					<template v-else>
						{{item.menu}}
						<transition name="el-fade-in-linear">
							<div class="center-second-tab-view" v-if="showActive=='show' + item.child[0].tableName">
								<div class="center-second-tab" v-for="(items,indexs) in item.child" :key="indexs" @click="menuClick(items)">
									{{items.menu}}
								</div>
							</div>
						</transition>
					</template>
				</div>
				<div class="center-tab" :class="activeName=='my order'?'is-active':''" @click="handleClick('my order')">my order</div>
				<div class="center-tab" :class="activeName=='我的address'?'is-active':''" @click="handleClick('我的address')">我的address</div>


				<div class="center-tab" :class="activeName=='我的Coupon'?'is-active':''" @click="handleClick('我的Coupon')">我的Coupon</div>
			</div>
			<div class="center-content-box">
				<div class="center-content-view" v-show="activeName=='Personal Center'">
					<el-form class="center-preview-pv" ref="sessionForm" :model="sessionForm" :rules="rules" label-width="180px">
						<el-form-item class="center-item" v-if="userTableName=='yonghu'" label="UserAccount" prop="yonghuzhanghao">
							<el-input v-model="sessionForm.yonghuzhanghao" placeholder="UserAccount" :disabled="ro.yonghuzhanghao"></el-input>
						</el-form-item>
						<el-form-item class="center-item" v-if="userTableName=='yonghu'" label="User Name" prop="yonghuxingming">
							<el-input v-model="sessionForm.yonghuxingming" placeholder="User Name" :disabled="ro.yonghuxingming"></el-input>
						</el-form-item>
						<el-form-item class="center-item" v-if="userTableName=='yonghu'" label="Profile Photo" prop="touxiang">
							<file-upload
								tip="Click to upload your avatar"
								action="file/upload"
								:limit="1"
								:multiple="true"
								:fileUrls="sessionForm.touxiang?sessionForm.touxiang:''"
								@change="yonghutouxiangHandleAvatarSuccess"
								></file-upload>
						</el-form-item>
						<el-form-item class="center-item" v-if="userTableName=='yonghu'" label="Gender" prop="xingbie">
							<el-select filterable v-model="sessionForm.xingbie" placeholder="Please select your gender" :disabled="ro.xingbie">
								<el-option v-for="(item, index) in dynamicProp.xingbie" :key="index" :label="item" :value="item"></el-option>
							</el-select>
						</el-form-item>
						<el-form-item class="center-item" v-if="userTableName=='yonghu'" label="Contact Information" prop="lianxifangshi">
							<el-input v-model="sessionForm.lianxifangshi" placeholder="Contact Information" :disabled="ro.lianxifangshi"></el-input>
						</el-form-item>
						<el-form-item class="center-item" v-if="userTableName=='yonghu'" label="余额">
							<div class="balance-item">
								<el-input v-model="sessionForm.money" placeholder="余额" readonly></el-input>
								<div class="balanceBtn" @click="dialogFormVisibleMoney = true">
									<span class="icon iconfont icon-tijiaoyanzi"></span>
									<span class="text">点我充值</span>
								</div>
							</div>
						</el-form-item>
						<el-form-item class="center-btn-item">
							<div class="updateBtn" type="primary" @click="onSubmit('sessionForm')">
								<span class="icon iconfont icon-kaitongfuwu"></span>
								<span class="text">更新信息</span>
							</div>
							<div class="closeBtn" type="danger" @click="logout">
								<span class="icon iconfont icon-shanchu10"></span>
								<span class="text">log Out</span>
							</div>
						</el-form-item>
					</el-form>
				</div>
				<div class="center-content-view" v-show="activeName=='Change Password'">
					<el-form v-if="psdType==1" class="center-preview-pv" ref="passwordForm" :model="passwordForm" :rules="passwordRules" label-width="180px">
						<el-form-item class="center-item" label="Original Password" prop="password">
							<el-input type="password" v-model="passwordForm.password" placeholder="Original Password"></el-input>
						</el-form-item>
						<el-form-item class="center-item" label="new password" prop="newpassword">
							<el-input type="password" v-model="passwordForm.newpassword" placeholder="new password"></el-input>
						</el-form-item>
						<el-form-item class="center-item" label="Confirm Password" prop="repassword">
							<el-input type="password" v-model="passwordForm.repassword" placeholder="Confirm Password"></el-input>
						</el-form-item>
						<el-form-item class="center-btn-item">
							<div class="updateBtn" type="primary" @click="updatePassword">
								<span class="icon iconfont icon-kaitongfuwu"></span>
								<span class="text">Change Password</span>
							</div>
						</el-form-item>
					</el-form>
				</div>
				<div class="center-content-view" v-show="activeName=='我的Coupon'">
					<div class="coupon_list">
						<div class="coupon" v-for="(item,index) in couponList" :key="index" :class="(item.status=='已过期'||item.status=='已使用')?'coupons':''">
							<div class="coupon_left">
								<div class="name">{{item.name}}</div>
								<div class="name">满{{item.fullamount}}减{{item.discountamount}}</div>
								<div class="date">{{item.startime}}-{{item.endtime}}</div>
								<div class="date">{{item.couponnumber}}</div>
								<div class="date">{{item.remark}}</div>
								<div class="date1" v-if="item.tablename">仅限 {{changePay(item.tablename)}} Product usage</div>
								<div class="date1" v-else>All categories of goods are available for use</div>
							</div>
							<div class="coupon_right">
								<div class="price">￥<span class="num">{{item.discountamount}}</span></div>
								<div class="btn" v-if="item.status=='可使用'">{{item.status}}</div>
							</div>
							<img v-if="item.status=='已过期'" class="no-coupon" src="@/assets/no-coupon.png" alt="">
							<img v-if="item.status=='已使用'" class="no-coupon" src="@/assets/finish-coupon.png" alt="">
						</div>
						<div class="noList" v-if="!couponList.length">
							暂无Coupon
						</div>
					</div>
				</div>
			</div>
		</div>
		<el-dialog title="User充值" :visible.sync="dialogFormVisibleMoney" width="726px" center>
			<el-form :model="chongzhiForm">
				<el-form-item label="充值amount" label-width="120px">
					<el-input type="number" v-model="chongzhiForm.money" autocomplete="off" placeholder="充值amount"></el-input>
				</el-form-item>
				<el-form-item label-width="120px">
					<el-radio-group v-model="chongzhiForm.radio">
						<el-radio style="margin-bottom: 30px" label="微信支付">
							<el-image
								style="width: 60px; height: 60px;vertical-align: middle;"
								:src="require('@/assets/weixin.png')"
								fit="fill"></el-image>
							<span style="display: inline-block;margin-left: 10px">微信支付</span>
						</el-radio>
						<el-radio label="支付宝支付">
							<el-image
								style="width: 60px; height: 60px;vertical-align: middle;"
								:src="require('@/assets/zhifubao.png')"
								fit="fill"></el-image>
							<span style="display: inline-block;margin-left: 10px">支付宝支付</span>
						</el-radio>
						<el-radio label="中国建设银行支付">
							<el-image
								style="width: 120px; height: 60px;vertical-align: middle;"
								:src="require('@/assets/jianshe.png')"
								fit="fill"></el-image>
						</el-radio>
						<el-radio label="中国农业银行支付">
							<el-image
								style="width: 126px; height: 60px;vertical-align: middle;"
								:src="require('@/assets/nongye.png')"
								fit="fill"></el-image>
						</el-radio>
						<el-radio label="中国银行支付">
							<el-image
								style="width: 140px; height: 60px;vertical-align: middle;"
								:src="require('@/assets/zhongguo.png')"
								fit="fill"></el-image>
						</el-radio>
						<el-radio label="交通银行支付">
							<el-image
								style="width: 120px; height: 60px;vertical-align: middle;"
								:src="require('@/assets/jiaotong.png')"
								fit="fill"></el-image>
						</el-radio>
					</el-radio-group>
				</el-form-item>
			</el-form>
			<div slot="footer" class="dialog-footer">
				<el-button @click="dialogFormVisibleMoney = false">取 消</el-button>
				<el-button type="primary" @click="chongzhi">确认充值</el-button>
				<el-button type="primary" @click="qrCodeClick(1)">二维码充值</el-button>
			</div>
		</el-dialog>
		<el-dialog title="支付" :visible.sync="qrCodeVisible" width="30%">
			<img src="@/assets/QRcode.png" style="width: 100%"></img>
			<div>
				<el-button type="primary" style="margin-left: 10px;" @click="qrCodeSave">确认支付</el-button>
				<el-button type="danger" style="margin-left: 10px;" @click="qrCodeVisible=false">cancel</el-button>
			</div>
		</el-dialog>
	</div>
</template>

<script>
	import config from '@/config/config';
	import menu from '@/config/menu';
	import Vue from 'vue';
	export default {
		//数据集合
		data() {
			return {
				title: 'Personal Center',
				showActive: '',
				activeName: 'Personal Center',
				baseUrl: config.baseUrl,
				sessionForm: {},
				ro: {},
				passwordForm: {},
				psdType: '1',
				passwordRules: {
					password: [
						{
							required: true,
							message: "password can not be empty",
							trigger: "blur"
						}
					],
					newpassword: [
						{
							required: true,
							message: "The new password cannot be empty",
							trigger: "blur"
						}
					],
					repassword: [
						{
							required: true,
							message: "Confirm password can not be empty",
							trigger: "blur"
						}
					]
				},
				rules: {},
				chongzhiForm: {
					money: '',
					radio: ''
				},
				menuList: [],
				disabled: false,
				dialogFormVisibleMoney: false,
				qrCodeVisible: false,
				qrCodeType: '',
				uploadUrl: config.baseUrl + 'file/upload',
				imageUrl: '',
				headers: {Token: localStorage.getItem('frontToken')},
				userTableName: localStorage.getItem('UserTableName'),
				dynamicProp: {},
				couponList: [],
				payList: this.$config.payList,
				sensitiveWordsArr: [],
			}
		},
		async created() {
			let menus = menu.list()
			for(let x in menus){
				if(menus[x].tableName == this.userTableName){
					for(let i in menus[x].backMenu){
						if(menus[x].backMenu[i].child&&menus[x].backMenu[i].child.length&&menus[x].backMenu[i].child[0].tableName.indexOf('exam')!=-1){
							menus[x].backMenu.splice(i,1)
						}
					}
					this.menuList = menus[x].backMenu
				}
			}
			if ('yonghu' == this.userTableName) {
				this.$set(this.sessionForm, 'yonghuzhanghao', null);
			}
			if ('yonghu' == this.userTableName) {
				this.$set(this.sessionForm, 'mima', null);
			}
			if ('yonghu' == this.userTableName) {
				this.$set(this.sessionForm, 'yonghuxingming', null);
			}
			if ('yonghu' == this.userTableName) {
				this.$set(this.sessionForm, 'touxiang', null);
			}
			if ('yonghu' == this.userTableName) {
				this.$set(this.sessionForm, 'xingbie', null);
			}
			if ('yonghu' == this.userTableName) {
				this.$set(this.sessionForm, 'lianxifangshi', null);
			}
			if ('yonghu' == this.userTableName) {
				this.$set(this.sessionForm, 'money', null);
			}
			if ('yonghu' == this.userTableName) {
				this.$set(this.sessionForm, 'status', null);
			}
			if ('yonghu' == this.userTableName) {
				this.$set(this.sessionForm, 'passwordwrongnum', null);
			}

			if ('yonghu' == this.userTableName) {
				if (this.rules['mima']){
					this.rules['mima'].push({ required: true, message: 'Please enter your password', trigger: 'blur' })
				}else if(!this.rules['mima']) {
					this.$set(this.rules, 'mima', [{ required: true, message: 'Please enter your password', trigger: 'blur' }]);
				}
				this.$set(this.rules, 'lianxifangshi', [{ required: false, validator: this.$validate.isMobile, trigger: 'blur' }]);
				this.$set(this.rules, 'money', [{ required: false, validator: this.$validate.isNumber, trigger: 'blur' }]);
				this.$set(this.rules, 'status', [{ required: false, validator: this.$validate.isIntNumer, trigger: 'blur' }]);
				this.$set(this.rules, 'passwordwrongnum', [{ required: false, validator: this.$validate.isIntNumer, trigger: 'blur' }]);
				this.ro = {
					yonghuzhanghao: true,
					mima: false,
					yonghuxingming: false,
					touxiang: false,
					xingbie: false,
					lianxifangshi: false,
					money: false,
					status: false,
					passwordwrongnum: false,
				}
			}

			this.init();
			await this.$http.get(`${localStorage.getItem('UserTableName')}/session`, {emulateJSON: true}).then(async res => {
				if (res.data.code == 0) {
					this.sessionForm = res.data.data
				}
			});
		},
		//方法集合
		methods: {
			init() {
				if ('yonghu' == this.userTableName) {
					this.dynamicProp.xingbie = 'male,female'.split(',');
				}
				this.getSensitiveWords()
			},
			getSensitiveWords(){
				this.$http.get('sensitivewords/detail/1').then(rs=>{
					this.sensitiveWordsArr = rs.data.data.content.split(',')
				})
			},
			setSession(){
				localStorage.setItem('sessionForm',JSON.stringify(this.sessionForm))
			},
			onSubmit(formName) {
				if(`yonghu` == this.userTableName && (this.sessionForm.yonghuzhanghao).toString().length<3){
					this.$message.error('UserAccount长度不能小于3');
					return
				}
				if(`yonghu` == this.userTableName && (this.sessionForm.yonghuzhanghao).toString().length>10){
					this.$message.error('UserAccount长度不能大于10');
					return
				}
				if(`yonghu` == this.userTableName && this.sessionForm.touxiang!=null){
					this.sessionForm.touxiang = this.sessionForm.touxiang.replace(new RegExp(this.$config.baseUrl,"g"),"");
				}
				this.$refs[formName].validate((valid) => {
					if (valid) {
						this.$http.post(this.userTableName + '/update', this.sessionForm).then(res => {
							if (res.data.code == 0) {
								this.setSession()
								this.$message({
									message: '更新成功',
									type: 'success',
									duration: 1500
								});
							}
						});
					} else {
						return false;
					}
				});
			},
			yonghutouxiangHandleAvatarSuccess(fileUrls) {
				this.sessionForm.touxiang = fileUrls;
			},
			chongzhi() {
				if (this.chongzhiForm.money == '') {
					this.$message({
						message: '请输入充值amount',
						type: 'error',
						duration: 1500
					});
					return;
				}
				if (this.chongzhiForm.money <= 0) {
					this.$message({
						message: '请输入正确的充值amount',
						type: 'error',
						duration: 1500
					});
					return;
				}
				if (this.chongzhiForm.radio == '') {
					this.$message({
						message: '请选择充值方式',
						type: 'error',
						duration: 1500
					});
					return;
				}
				if(!this.sessionForm.money) {
					this.sessionForm.money = parseFloat(this.chongzhiForm.money)
				}else{
					this.sessionForm.money = parseFloat(this.sessionForm.money) + parseFloat(this.chongzhiForm.money);
				}
				
				this.$http.post(this.userTableName + '/update', this.sessionForm).then(res => {
					if (res.data.code == 0) {
						this.$http.post('chargerecord/add',{
							username: localStorage.getItem("username"),
							role: localStorage.getItem("frontRole"),
							amount: parseFloat(this.chongzhiForm.money),
							userid: this.sessionForm.id
						}).then(rs=>{
							this.setSession()
							this.$message({
								message: '充值成功',
								type: 'success',
								duration: 1500,
								onClose: () => {
									this.dialogFormVisibleMoney = false;
								}
							});
						})
					}
				});
			},
			qrCodeClick(type=1){
				if(type==1) {
					if (this.chongzhiForm.money == '') {
						this.$message({
							message: '请输入充值amount',
							type: 'error',
							duration: 1500
						});
						return;
					}
					if (this.chongzhiForm.money <= 0) {
						this.$message({
							message: '请输入正确的充值amount',
							type: 'error',
							duration: 1500
						});
						return;
					}
				}
				this.qrCodeType = type
				this.qrCodeVisible = true
			},
			qrCodeSave(){
				if(this.qrCodeType==1) {
					if(!this.sessionForm.money) {
						this.sessionForm.money = parseFloat(this.chongzhiForm.money)
					}else{
						this.sessionForm.money = parseFloat(this.sessionForm.money) + parseFloat(this.chongzhiForm.money);
					}
					
					this.$http.post(this.userTableName + '/update', this.sessionForm).then(res => {
						if (res.data.code == 0) {
							this.$http.post('chargerecord/add',{
								username: localStorage.getItem("username"),
								role: localStorage.getItem("frontRole"),
								amount: parseFloat(this.chongzhiForm.money),
								userid: this.sessionForm.id
							}).then(rs=>{
								this.setSession()
								this.$message({
									message: '充值成功',
									type: 'success',
									duration: 1500,
									onClose: () => {
										this.chongzhiForm.money = ''
										this.dialogFormVisibleMoney = false;
										this.qrCodeVisible = false;
									}
								});
							})
						}
					});
				}
			},
			handleClick(name) {
				switch(name) {
					case 'Personal Center':
						this.activeName = name
						this.$router.push('/index/center');
						break;
					case 'Change Password':
						this.activeName = name
						this.passwordForm = {
							password: '',
							newpassword: '',
							repassword: '',
						}
						this.psdType = '1'
						this.$forceUpdate()
						break;
					case 'my order':
						this.$router.push('/index/shop-order/order');
						break;
					case '我的address':
						this.$router.push('/index/shop-address/list');
						break;
					case 'My likes':
						localStorage.setItem('storeupType', 21);
						this.$router.push('/index/storeup');
						break;
					case 'my favorite':
						localStorage.setItem('storeupType', 1);
						this.$router.push('/index/storeup');
						break;
					case 'My comment':
						localStorage.setItem('storeupType', 81);
						this.$router.push('/index/storeup');
						break;
					case '我的Coupon':
						this.activeName = name
						this.getMyList()
						break;
				}

				this.title = event.target.outerText;
			},
			async updatePassword(){
				this.$refs["passwordForm"].validate(async valid => {
					if (valid) {
						var password = "";
						if (this.sessionForm.mima) {
							password = this.sessionForm.mima;
						} else if (this.sessionForm.password) {
							password = this.sessionForm.password;
						}
						if (this.userTableName == 'yonghu') {
							if(this.passwordForm.newpassword && (this.passwordForm.newpassword.length<3)){
								this.$message.error(`The new password must be at least 3 characters long`);
								return
							}
							if(this.passwordForm.newpassword && (this.passwordForm.newpassword.length>10)){
								this.$message.error(`The new password cannot be longer than 10 characters`);
								return
							}
						}
						if (this.passwordForm.password != password) {
							this.$message.error("The original password is incorrect");
							return;
						}
						if (this.passwordForm.newpassword != this.passwordForm.repassword) {
							this.$message.error("两次Password输入不一致");
							return;
						}
						if (this.passwordForm.newpassword == this.passwordForm.password) {
							this.$message.error("The new password is the same as the original password！");
							return;
						}
						this.sessionForm.password = this.passwordForm.newpassword;
						this.sessionForm.mima = this.passwordForm.newpassword;
						this.$http.post(`${this.userTableName}/update`,this.sessionForm).then(({data})=>{
							if (data && data.code === 0) {
								this.$message({
									message: "Change Password成功,下次LoginSystem生效",
									type: "success",
									duration: 1500,
									onClose: () => {
									}
								});
								this.setSession()
							} else {
								this.$message.error(data.msg);
							}
						});
					}
				})
			},
			logout() {
				localStorage.clear();
				Vue.http.headers.common['Token'] = "";
				this.$router.push('/index/home');
				this.activeIndex = '0'
				localStorage.setItem('keyPath', this.activeIndex)
				this.$forceUpdate()
				this.$message({
					message: '登出成功',
					type: 'success',
					duration: 1500,
				});
			},
			getMyList() {
				this.$http.get('mycoupon/page').then(res => {
					if (res.data && res.data.code == 0) {
						for (let x in res.data.data.list) {
							if (!this.isBetweenTime(this.getCurDateTime(), [res.data.data.list[x].startime, res
									.data.data.list[x].endtime
								]) && res.data.data.list[x].status != '已使用' && res.data.data.list[x].status !=
								'已过期') {
								res.data.data.list[x].status = '已过期'
								this.$http.post('mycoupon/update', res.data.data.list[x]).then(obj => {})
							} else if (this.isBetweenTime(this.getCurDateTime(), [res.data.data.list[x]
									.startime, res.data.data.list[x].endtime
								]) && res.data.data.list[x].status != '已使用' && res.data.data.list[x].status !=
								'可使用') {
								res.data.data.list[x].status = '可使用'
								this.$http.post('mycoupon/update', res.data.data.list[x]).then(obj => {})
							}
						}
						this.couponList = res.data.data.list
					}
				})
			},
			isBetweenTime(currentDate, timeQuantum) {
				let isBetween = true;
				let currentTime = new Date(currentDate);
				let startTime = new Date(timeQuantum[0]);
				let endTime = new Date(timeQuantum[1]);
				let t1 = currentTime.getTime() - startTime.getTime();
				let t2 = currentTime.getTime() - endTime.getTime();
				if (t1 < 0 || t2 > 0) {
					isBetween = false;
				}
				return isBetween;
			},
			changePay(e){
				for(let x in this.payList) {
					if(this.payList[x].roleName == e) {
						return this.payList[x].tableName
					}
				}
			},
			hasBack(name,tablename){
				if(name=='Order Management') {
					return false
				}
				if(name=='Coupon Management') {
					return false
				}
				if(name.indexOf('章节')!=-1&&tablename.substring(0,7)=='chapter') {
					return false
				}
				return true
			},
			menuClick(row,length=1) {
				if(length==1) {
					if(row.tableName=='storeup') {
						localStorage.setItem('storeupType', row.menuJump);
						this.$router.push('/index/storeup');
						return false
					}
					this.$router.push(`/index/${row.tableName}?centerType=1`);
				}
			},
			centerTabEnter(name){
				this.showActive = name?('show' + name):''
			},
		}
	}
</script>

<style rel="stylesheet/scss" lang="scss" scoped>
	.center-preview {
		padding: 0 7%;
		margin: 10px auto 30px;
		background: none;
		display: flex;
		width: 100%;
		justify-content: flex-start;
		align-items: flex-start;
		position: relative;
		flex-wrap: wrap;
		.center-title {
			padding: 10px;
			margin: 0 0 20px;
			color: #333;
			font-weight: 550;
			display: block;
			font-size: 28px;
			border-color: #ddd;
			line-height: 1.5;
			background: rgba(255,255,255,.1);
			width: 100%;
			border-width: 1px 0;
			border-style: solid;
			text-align: center;
		}
		.center-info {
			border-radius: 10px;
			padding: 0;
			box-shadow: none;
			margin: 20px 50px 0 0;
			color: #555;
			background: #ffffff;
			width: 300px;
			font-size: 16px;
			float: left;
			height: auto;
			.center-info-title {
				color: #333;
				font-weight: 500;
				width: 100%;
				font-size: 24px;
				border-color: #efefef;
				border-width: 1px 0;
				line-height: 60px;
				border-style: solid;
				text-align: center;
				height: 60px;
			}
			.img-box {
				width: 100%;
				font-size: 0;
				border-color: #efefef;
				border-width: 0 0 1px 0;
				border-style: solid;
				height: auto;
				img {
					border-radius: 100%;
					margin: 10px auto;
					object-fit: cover;
					display: block;
					width: 80px;
					border-color: #efefef;
					border-width: 0 0 1px 0;
					border-style: solid;
					height: 80px;
				}
			}
			.info-item1 {
				padding: 0 0px;
				display: inline-block;
				width: 100%;
				border-color: #efefef;
				border-width: 0 0 1px 0;
				line-height: 40px;
				border-style: solid;
				height: auto;
				.icon {
					padding: 0 5px;
					color: inherit;
					display: inline-block;
					font-size: inherit;
				}
				.label {
					color: inherit;
					display: inline-block;
					font-size: inherit;
				}
				.text {
					color: inherit;
					display: inline-block;
					font-size: inherit;
				}
			}
			.info-item2 {
				padding: 0 0px;
				display: inline-block;
				width: 100%;
				border-color: #efefef;
				border-width: 0 0 1px 0;
				line-height: 40px;
				border-style: solid;
				height: auto;
				.icon {
					padding: 0 5px;
					color: inherit;
					display: inline-block;
					font-size: inherit;
				}
				.label {
					color: inherit;
					display: inline-block;
					font-size: inherit;
				}
				.text {
					color: inherit;
					display: inline-block;
					font-size: inherit;
				}
			}
			.info-item3 {
				padding: 0 0px;
				display: inline-block;
				width: 100%;
				border-color: #efefef;
				border-width: 0 0 1px 0;
				line-height: 40px;
				border-style: solid;
				height: auto;
				.icon {
					padding: 0 5px;
					color: inherit;
					display: inline-block;
					font-size: inherit;
				}
				.label {
					color: inherit;
					display: inline-block;
					font-size: inherit;
				}
				.text {
					color: inherit;
					display: inline-block;
					font-size: inherit;
				}
			}
			.info-item4 {
				padding: 0 0px;
				display: inline-block;
				width: 100%;
				border-color: #efefef;
				border-width: 0 0 1px 0;
				line-height: 40px;
				border-style: solid;
				height: auto;
				.icon {
					padding: 0 5px;
					color: inherit;
					display: inline-block;
					font-size: inherit;
				}
				.label {
					color: inherit;
					display: inline-block;
					font-size: inherit;
				}
				.text {
					color: inherit;
					display: inline-block;
					font-size: inherit;
				}
			}
			.info-item5 {
				padding: 0 0px;
				display: inline-block;
				width: 100%;
				border-color: #efefef;
				border-width: 0 0 1px 0;
				line-height: 40px;
				border-style: solid;
				height: auto;
				.icon {
					padding: 0 5px;
					color: inherit;
					display: inline-block;
					font-size: inherit;
				}
				.label {
					color: inherit;
					display: inline-block;
					font-size: inherit;
				}
				.text {
					color: inherit;
					display: inline-block;
					font-size: inherit;
				}
			}
			.info-item6 {
				padding: 0 0px;
				display: inline-block;
				width: 100%;
				border-color: #efefef;
				border-width: 0 0 1px 0;
				line-height: 40px;
				border-style: solid;
				height: auto;
				.icon {
					padding: 0 5px;
					color: inherit;
					display: inline-block;
					font-size: inherit;
				}
				.label {
					color: inherit;
					display: inline-block;
					font-size: inherit;
				}
				.text {
					color: inherit;
					display: inline-block;
					font-size: inherit;
				}
			}
		}
		.center-box {
			border-radius: 10px;
			padding: 0;
			margin: 20px 0 0;
			background: none;
			flex: 1;
			width: calc(100% - 350px);
			.center-tab-view {
				padding: 10px 20px;
				background: rgba(255,255,255,.1);
				display: block;
				width: 100%;
				min-height: 66px;
				border-color: #e6e6e6;
				border-width: 1px 0 0;
				line-height: 1.5;
				border-style: solid;
				text-align: center;
			}
			.center-tab-view .center-tab {
				border: 0;
				padding: 0 0px;
				margin: 0 10px 0 0;
				color: #333;
				font-weight: 500;
				display: inline-block;
				font-size: 16px;
				line-height: 40px;
				float: left;
				background: none;
				position: relative;
				list-style: none;
				min-width: 100px;
				height: 40px;
				.center-second-tab-view {
					padding: 0 10px;
					z-index: 999;
					background: #fff;
					width: 100%;
					position: relative;
					.center-second-tab {
						color: #666;
						width: 100%;
						font-size: 15px;
						border-color: #eee;
						border-width: 0 0 1px;
						border-style: solid;
					}
					.center-second-tab:hover {
						cursor: pointer;
						color: #009899;
					}
				}
			}
			.center-tab-view .center-tab:hover {
				border-radius: 0 0 22px;
				padding: 0 0px;
				color: #fff;
				background: #009899;
				font-weight: 500;
				font-size: 16px;
				line-height: 40px;
				position: relative;
				text-align: center;
				height: 40px;
			}
			.center-tab-view .center-tab.is-active {
				padding: 0 0px;
				margin: 0 10px 0 0;
				color: #fff;
				font-weight: 500;
				font-size: 16px;
				line-height: 40px;
				float: left;
				border-radius: 0 0 22px;
				background: #009899;
				position: relative;
				text-align: center;
				min-width: 100px;
				height: 40px;
			}
			.center-content-box {
				padding: 30px 15% 30px 3%;
				overflow: hidden;
				background: #fff;
				width: 100%;
				clear: both;
			}
			.center-content-view {
				width: 100%;
			}
			.center-preview-pv {
				.center-item.el-form-item {
					padding: 0px;
					margin: 0 0 10px;
					background: none;
					/deep/ .el-form-item__label {
						padding: 0 10px 0 0;
						color: #666;
						white-space: nowrap;
						font-weight: 500;
						width: 180px;
						font-size: 16px;
						line-height: 40px;
						text-align: right;
					}
					.el-form-item__content {
						margin-left: 180px;
					}
					.el-input {
						width: 100%;
					}
					.el-input /deep/ .el-input__inner {
						border: 1px solid #ddd;
						border-radius: 4px;
						padding: 0 12px;
						box-shadow: none;
						outline: none;
						color: #333;
						width: 100%;
						font-size: 16px;
						height: 40px;
					}
					.el-input /deep/ .el-input__inner[readonly="readonly"] {
						border: 0px solid #ddd;
						cursor: not-allowed;
						border-radius: 4px;
						padding: 0 12px;
						box-shadow: none;
						outline: none;
						color: rgba(85, 85, 127, 1.0);
						width: 100%;
						font-size: 16px;
						height: 40px;
					}
					.el-select {
						width: 100%;
					}
					.el-select /deep/ .el-input__inner {
						border: 1px solid #ddd;
						border-radius: 4px;
						padding: 0 10px;
						box-shadow: none;
						outline: none;
						color: #333;
						width: 100%;
						font-size: 16px;
						height: 40px;
					}
					.el-select /deep/ .is-disabled .el-input__inner {
						border: 0px solid #ddd;
						cursor: not-allowed;
						border-radius: 4px;
						padding: 0 10px;
						box-shadow: none;
						outline: none;
						color: #333;
						background: #eee;
						width: 100%;
						font-size: 16px;
						height: 40px;
					}
					.el-date-editor {
						width: 100%;
					}
					.el-date-editor /deep/ .el-input__inner {
						border: 1px solid #ddd;
						border-radius: 4px;
						padding: 0 10px 0 30px;
						box-shadow: none;
						outline: none;
						color: #333;
						width: 100%;
						font-size: 16px;
						height: 40px;
					}
					.el-date-editor /deep/ .el-input__inner[readonly="readonly"] {
						border: 0;
						cursor: not-allowed;
						border-radius: 4px;
						padding: 0 10px 0 30px;
						box-shadow: none;
						outline: none;
						color: #333;
						background: #eee;
						width: 100%;
						font-size: 16px;
						height: 40px;
					}
					/deep/ .el-upload--picture-card {
						background: transparent;
						border: 0;
						border-radius: 0;
						width: auto;
						height: auto;
						line-height: initial;
						vertical-align: middle;
					}
					/deep/ .upload .upload-img {
						border: 1px solid #ddd;
						cursor: pointer;
						border-radius: 6px;
						color: #999;
						width: 80px;
						font-size: 26px;
						line-height: 80px;
						text-align: center;
						height: 80px;
					}
					/deep/ .el-upload-list .el-upload-list__item {
						border: 1px solid #ddd;
						cursor: pointer;
						border-radius: 6px;
						color: #999;
						width: 80px;
						font-size: 26px;
						line-height: 80px;
						text-align: center;
						height: 80px;
						font-size: 14px;
						line-height: 1.8;
					}
					/deep/ .el-upload .el-icon-plus {
						border: 1px solid #ddd;
						cursor: pointer;
						border-radius: 6px;
						color: #999;
						width: 80px;
						font-size: 26px;
						line-height: 80px;
						text-align: center;
						height: 80px;
					}
					/deep/ .el-upload__tip {
						color: #666;
						font-size: 15px;
					}
					/deep/ .el-input__inner::placeholder {
						color: #123;
						font-size: 16px;
					}
					.editor {
						border: 0px solid #ddd;
						border-radius: 4px;
						box-shadow: none;
						outline: none;
						color: #333;
						width: 100%;
						font-size: 14px;
						line-height: 32px;
					}
					.editor /deep/.ql-toolbar {
						background: none;
					}
					.editor /deep/.ql-container {
						background: none;
						min-height: 180px;
					}
					.editor /deep/.ql-container .ql-blank::before {
						color: #999;
					}
					.balance-item {
						display: block;
						.el-input {
							width: auto;
						}
						.el-input /deep/ .el-input__inner {
							border: 1px solid #ddd;
							border-radius: 4px;
							padding: 0 12px;
							box-shadow: none;
							outline: none;
							color: #333;
							background: #fff;
							display: inline-block;
							width: 200px;
							font-size: 16px;
							height: 40px;
						}
						.balanceBtn {
							border: 0;
							cursor: pointer;
							border-radius: 4px;
							padding: 0 15px;
							margin: 0 20px 0 0;
							outline: none;
							background: #009899;
							display: inline-block;
							width: auto;
							font-size: 14px;
							line-height: 40px;
							height: 40px;
							.icon {
								color: rgba(255, 255, 255, 1);
							}
							.text {
								color: #fff;
								font-size: 16px;
							}
						}
						.balanceBtn:hover {
							opacity: 0.8;
							.icon {
								color: #fff;
							}
							.text {
								color: #fff;
							}
						}
					}
				}
				.center-btn-item {
					padding: 0;
					margin: 40px auto 0;
					background: none;
					width: 100%;
					.updateBtn {
						border: 0;
						cursor: pointer;
						border-radius: 4px;
						padding: 0 15px;
						margin: 0 20px 0 0;
						outline: none;
						background: #009899;
						display: inline-block;
						width: auto;
						font-size: 16px;
						line-height: 40px;
						height: 40px;
						.icon {
							color: rgba(255, 255, 255, 1);
						}
						.text {
							color: rgba(255, 255, 255, 1);
						}
					}
					.updateBtn:hover {
						opacity: 0.7;
						.icon {
							color: #fff;
						}
						.text {
							color: #fff;
						}
					}
					.closeBtn {
						border: 0;
						cursor: pointer;
						border-radius: 4px;
						padding: 0 15px;
						margin: 0 20px 0 0;
						outline: none;
						background: #99b5b3;
						display: inline-block;
						width: auto;
						font-size: 16px;
						line-height: 40px;
						height: 40px;
						.icon {
							color: #fff;
						}
						.text {
							color: #fff;
						}
					}
					.closeBtn:hover {
						opacity: 0.7;
						.icon {
							color: #fff;
						}
						.text {
							color: #fff;
						}
					}
				}
				.el-date-editor.el-input {
					width: auto;
				}
			}
		}
	}
	.coupon_list {
		width: 100%;
		display: flex;
		flex-wrap: wrap;
		.coupon {
			width: 49%;
			margin: 0 1% 20px 0;
			background: url('../../assets/coupon.png');
			background-repeat: no-repeat;
			background-position: center center;
			background-size: cover;
			padding: 60px 30px;
			display: flex;
			align-items: center;
			position: relative;
			.no-coupon {
				position: absolute;
				width: 80px;
				right: 20px;
				top: 20px;
			}
			.coupon_left {
				flex: 1;
				color: #000;
				.name {
					font-size: 22px;
					line-height: 1.5;
				}
				.date {
					font-size: 14px;
					line-height: 1.5;
				}
				.date1 {
					font-size: 12px;
					line-height: 1.5;
					color: #FF0800;
				}
			}
			.coupon_right {
				display: flex;
				flex-direction: column;
				align-items: center;
				.price {
					color: #FF0800;
					font-size: 20px;
					padding: 0 0 10px;
	  
					.num {
						font-size: 28px;
					}
				}
				.btn {
					width: 100px;
					height: 30px;
					line-height: 30px;
					border-radius: 30px;
					background: #FF0800;
					text-align: center;
					color: #fff;
					font-size: 18px;
					cursor: pointer;
				}
			}
		}
		.coupons {
			filter: grayscale(100%);
		}
		.noList {
			color: #9e9e9e;
			width: 100%;
			text-align: center;
			padding: 60px 0;
		}
	}
</style>
