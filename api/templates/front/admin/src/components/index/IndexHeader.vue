<template>
	<div class="navbar">
		<div class="title">
			<span class="title-name">{{this.$project.projectName}}</span>
		</div>
		<!-- 天气 -->
		<div class="weather" v-if="weather.day">
			<div>{{weather.city}}</div>
			<div>{{weather.day.tem}}°</div>
			<div>{{weather.day.wea}}</div>
			<div>{{weather.day.win}}</div>
			<div>{{weather.day.win_speed}}</div>
		</div>
		<!-- 时间 -->
		<div class="times">{{times}}</div>
		<div class="btn-box">
			<el-button class="go-btn" type="primary" @click="goClick">
				<span class="icon iconfont icon-fangdajing07"></span>
				前进
			</el-button>
			<el-button class="back-btn" type="primary" @click="backClick">
				<span class="icon iconfont "></span>
				
			</el-button>
			<el-button class="refresh-btn" type="primary" @click="refreshClick">
				<span class="icon iconfont icon-fangdajing07"></span>
				刷新
			</el-button>
			<el-button class="loginout-btn" type="primary" @click="onLogout">
				<span class="icon iconfont icon-fangdajing07"></span>
				Exit
			</el-button>
		</div>
		<el-dropdown class="dropdown-box" @command="handleCommand" trigger="click">
			<div class="el-dropdown-link">
				<el-image v-if="avatar" :src="avatar?this.$base.url + avatar : require('@/assets/img/avator.png')" fit="cover"></el-image>
				<span class="label">Welcome& </span>
				<span class="nickname">{{this.$storage.get('adminName')}}</span>
				<span class="icon iconfont "></span>
			</div>
			<el-dropdown-menu class="top-el-dropdown-menu" slot="dropdown">
				<el-dropdown-item class="item1" :command="''">
					<span class="icon iconfont icon-home19"></span>
					Main Page
				</el-dropdown-item>
				<el-dropdown-item class="item2" :command="'center'">
					<span class="icon iconfont icon-touxiang09"></span>
					Personal Center
				</el-dropdown-item>
				<el-dropdown-item v-if="this.$storage.get('sessionTable')!='users'" class="item3" :command="'front'">
					<span class="icon iconfont icon-fanhui19"></span>
					Exit到前台
				</el-dropdown-item>
				<el-dropdown-item v-if="this.$storage.get('sessionTable')=='users'" class="item3" :command="'backUp'">
					<span class="icon iconfont icon-fanhui19"></span>
					Data Backup
				</el-dropdown-item>
				<el-dropdown-item class="item4" :command="'logout'">
					<span class="icon iconfont icon-guanbi19"></span>
					log Out
				</el-dropdown-item>
			</el-dropdown-menu>
		</el-dropdown>
	</div>
</template>

<script>
	import {
		Loading
	} from 'element-ui';
	import axios from 'axios';
	export default {
		data() {
			return {
				dialogVisible: false,
				ruleForm: {},
				user: null,
				// 时间
				times: '',
				// 天气
				weather: {},
				topLogoUrl: '',
			};
		},
		created() {
			this.$http.get('config/info?name=bTopLogo',).then(rs=>{this.topLogoUrl = rs.data.data?rs.data.data.value:''})
			this.$nextTick(() => {
				// 获取时间
				this.setTimes()
			})
			// 获取天气
			this.getWeather()
		},
		computed: {
			avatar(){
				return this.$storage.get('headportrait')?this.$storage.get('headportrait'):''
			},
		},
		mounted() {
		},
		methods: {
			// 前进
			goClick(){
				history.go(1)
			},
			// 
			backClick(){
				history.go(-1)
			},
			// 刷新
			refreshClick(){
				window.location.reload()
			},
			// 获取当前时间
			setTimes() {
				setInterval(()=>{
					let d = new Date()
					this.times = d.getFullYear() + '-' + ((d.getMonth() + 1)<10?('0' + (d.getMonth() + 1)):(d.getMonth() + 1)) + '-' + (d.getDate()<10?('0' + d.getDate()):d.getDate()) + ' ' + (d.getHours()<10?('0' + d.getHours()):d.getHours()) + ':' + (d.getMinutes()<10?('0' + d.getMinutes()):d.getMinutes()) + ':' + (d.getSeconds()<10?('0' + d.getSeconds()):d.getSeconds())
				},1000)
			},
			// 获取当前城市天气
			getWeather(){
				axios({
					method: 'get',
					url: 'http://gfeljm.tianqiapi.com/free/v2031?appid=69475998&appsecret=rldbX1Zl'
				}).then(res => {
					this.weather = res.data
				})
			},
			handleCommand(name) {
				if (name == 'logout') {
					this.onLogout()
				} 
				else if (name == 'front') {
					this.onIndexTap()
				}
				else if (name == 'backUp'){
					this.backUp()
				}
				else {
					let router = this.$router
					name = '/'+name
					router.push(name)
				}
			},
			onLogout() {
				let storage = this.$storage
				let router = this.$router
				storage.clear()
				this.$store.dispatch('tagsView/delAllViews')
				router.replace({
					name: "login"
				});
			},
			onIndexTap(){
				localStorage.setItem("frontToken", localStorage.getItem("Token"));
				localStorage.setItem("frontRole", localStorage.getItem("role"));
				localStorage.setItem("frontSessionTable", localStorage.getItem("sessionTable"));
				localStorage.setItem("frontHeadportrait", localStorage.getItem("headportrait"));
				localStorage.setItem("UserTableName", localStorage.getItem("sessionTable"));
				localStorage.setItem("frontUserid", localStorage.getItem("userid"));
				localStorage.setItem("username", localStorage.getItem("adminName"));
				window.location.href = `${this.$base.indexUrl}`
			},
			backUp() {
				this.$confirm('YesNo备份数据库?', 'Data Backuphint', {
					confirmButtonText: 'Yes',
					cancelButtonText: 'No',
					type: 'warning'
				}).then(() => {
					this.$http({
						url: '/mysqldump',
						method: "get"
					}).then(({
						data
					}) => {
						if (data) {
							const binaryData = [];
							binaryData.push(data);
							const objectUrl = window.URL.createObjectURL(new Blob(binaryData, {
								type: 'application/pdf;chartset=UTF-8'
							}))
							const a = document.createElement('a')
							a.href = objectUrl
							a.download = 'mysql.dmp'
							// a.click()
							// 下面这个写法兼容火狐
							a.dispatchEvent(new MouseEvent('click', {
								bubbles: true,
								cancelable: true,
								view: window
							}))
							window.URL.revokeObjectURL(data)
							message.message("Data Backup成功")
						} else {
							let message = this.$message
							message.error(data.msg);
						}
					});
				});
			},
		}
	};
</script>


<style lang="scss" scoped>
	.navbar {
		.title {
			margin: 0;
			left: 70px;
			display: flex;
			width: auto;
			position: absolute;
			text-align: center;
			.title-name {
				padding: 0;
				color: #000;
				font-weight: 600;
				font-size: 26px;
				line-height: 44px;
			}
		}
		.weather {
			padding: 0;
			margin: 0 50px 0 0;
			color: #000000;
			align-content: center;
			display: flex;
			width: auto;
			font-size: 15px;
			justify-content: center;
			align-items: center;
			flex-wrap: wrap;
			order: 2;
			div:nth-child(1) {
				padding: 0 4px;
				color: inherit;
				white-space: nowrap;
				font-size: inherit;
				line-height: 1.5;
			}
			div:nth-child(2) {
				padding: 0 4px;
				color: inherit;
				font-size: inherit;
				line-height: 1.5;
			}
			div:nth-child(3) {
				padding: 0 4px;
				color: inherit;
				font-size: inherit;
				line-height: 1.5;
			}
			div:nth-child(4) {
				padding: 0 4px;
				color: inherit;
				font-size: inherit;
				line-height: 1.5;
			}
			div:nth-child(5) {
				padding: 0 4px;
				color: inherit;
				font-size: inherit;
				line-height: 1.5;
			}
		}
		.times {
			padding: 0 4px;
			color: #333;
			display: none;
			font-size: 16px;
			line-height: 44px;
		}
		.btn-box {
			left: 10px;
			display: flex;
			width: auto;
			position: absolute;
			// 前进
			.go-btn {
				border: 0;
				cursor: pointer;
				padding: 0 10px;
				margin: 0;
				color: rgba(255, 255, 255, 1);
				display: none;
				font-size: 14px;
				line-height: 44px;
				border-radius: 4px;
				outline: none;
				background: rgba(64, 158, 255, 1);
				width: auto;
				height: 44px;
				.iconfont {
					margin: 0 4px 0 0;
					color: rgba(255, 255, 255, 1);
					font-size: 14px;
				}
			}
			.go-btn:hover {
				opacity: 0.5;
			}
			// 
			.back-btn {
				border: 0;
				cursor: pointer;
				border-radius: 4px;
				padding: 0;
				margin: 0;
				outline: none;
				color: #666;
				background: none;
				width: auto;
				font-size: 14px;
				line-height: auto;
				height: auto;
				.iconfont {
					border-radius: 4px;
					margin: 0;
					color: #666;
					background: url(http://codegen.caihongy.cn/20250901/dc289505d43846df8b20e604a14db78d.png) no-repeat center top / 100% 100%;
					display: block;
					width: 40px;
					font-size: 14px;
					height: 40px;
				}
			}
			.back-btn:hover {
				opacity: 0.8;
			}
			// 刷新
			.refresh-btn {
				border: 0;
				cursor: pointer;
				padding: 0 10px;
				margin: 0;
				color: rgba(255, 255, 255, 1);
				display: none;
				font-size: 14px;
				line-height: 44px;
				border-radius: 4px;
				outline: none;
				background: rgba(64, 158, 255, 1);
				width: auto;
				height: 44px;
				.iconfont {
					margin: 0 4px 0 0;
					color: rgba(255, 255, 255, 1);
					font-size: 14px;
				}
			}
			.refresh-btn:hover {
				opacity: 0.5;
			}
			// Exit
			.loginout-btn {
				border: 0;
				cursor: pointer;
				padding: 0 10px;
				margin: 0;
				color: rgba(255, 255, 255, 1);
				display: none;
				font-size: 14px;
				line-height: 44px;
				border-radius: 4px;
				outline: none;
				background: rgba(64, 158, 255, 1);
				width: auto;
				height: 44px;
				.iconfont {
					margin: 0 4px 0 0;
					color: rgba(255, 255, 255, 1);
					font-size: 14px;
				}
			}
			.loginout-btn:hover {
				opacity: 0.5;
			}
		}
		.dropdown-box {
			color: #666;
			display: flex;
			width: auto;
			font-size: 16px;
			order: 11;
			.el-dropdown-link {
				display: flex;
				align-items: center;
				.el-image {
					border: 1px dashed #666;
					border-radius: 0;
					margin: 0 10px;
					object-fit: cover;
					display: inline-block;
					width: 50px;
					height: 50px;
				}
				.label {
					color: #000000;
					display: none;
					font-size: 16px;
					line-height: 32px;
				}
				.nickname {
					color: #000000;
					display: none;
					font-size: 16px;
					line-height: 32px;
				}
				.iconfont {
					border: 1px dashed #666;
					border-radius: 4px;
					margin: 0;
					color: #666;
					background: url(http://codegen.caihongy.cn/20250901/e4bc475d6c7145bfbd7d5428b73222ce.png) no-repeat center top / 100% 100%;
					display: block;
					width: 50px;
					font-size: 14px;
					height: 50px;
				}
			}
		}
	}
	.top-el-dropdown-menu {
		border: 1px solid #EBEEF5;
		border-radius: 4px;
		padding: 10px 0;
		box-shadow: 0 2px 12px 0 rgba(0,0,0,.1);
		margin: 18px 0;
		background: #FFF;
		li.el-dropdown-menu__item.item1 {
			cursor: pointer;
			padding: 0 20px;
			margin: 0;
			outline: 0;
			color: #606266;
			background: #fff;
			font-size: 14px;
			line-height: 36px;
			list-style: none;
			.iconfont {
				margin: 0 4px 0 0;
				color: #000;
				font-size: 14px;
			}
		}
		li.el-dropdown-menu__item.item1:hover {
			background: #ecf5ff;
		}
		li.el-dropdown-menu__item.item2 {
			cursor: pointer;
			padding: 0 20px;
			margin: 0;
			outline: 0;
			color: #606266;
			background: #fff;
			font-size: 14px;
			line-height: 36px;
			list-style: none;
			.iconfont {
				margin: 0 4px 0 0;
				color: #000;
				font-size: 14px;
			}
		}
		li.el-dropdown-menu__item.item2:hover {
			background: #ecf5ff;
		}
		li.el-dropdown-menu__item.item3 {
			cursor: pointer;
			padding: 0 20px;
			margin: 0;
			outline: 0;
			color: #606266;
			background: #fff;
			font-size: 14px;
			line-height: 36px;
			list-style: none;
			.iconfont {
				margin: 0 4px 0 0;
				color: #000;
				font-size: 14px;
			}
		}
		li.el-dropdown-menu__item.item3:hover {
			background: #ecf5ff;
		}
		li.el-dropdown-menu__item.item4 {
			cursor: pointer;
			padding: 0 20px;
			margin: 0;
			outline: 0;
			color: #606266;
			background: #fff;
			font-size: 14px;
			line-height: 36px;
			list-style: none;
			.iconfont {
				margin: 0 4px 0 0;
				color: #000;
				font-size: 14px;
			}
		}
		li.el-dropdown-menu__item.item4:hover {
			background: #ecf5ff;
		}
	}
</style>
